"""
Model and tokenizer loading utilities for Qwen3-TTS.
"""

# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_39134be6e1'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()

import os
import gc
from weakref import WeakValueDictionary
import torch
import logging
from pathlib import Path
from typing import Optional, Dict, Any

import folder_paths
from huggingface_hub import snapshot_download

from .model_info import (
    MODEL_CONFIGS,
    TOKENIZER_CONFIGS,
    AVAILABLE_QWEN3TTS_MODELS,
    AVAILABLE_TOKENIZERS,
)

logger = logging.getLogger("FL_Qwen3TTS")

# Global cache for loaded models
LOADED_MODELS_CACHE: Dict[str, Any] = {}
LOADED_TOKENIZERS_CACHE: Dict[str, Any] = {}
# Graph outputs control the CPU model lifetime. Do not share placement with training.
_INFERENCE_MODELS = WeakValueDictionary()


def get_qwen3tts_models_dir() -> Path:
    """Get the directory for Qwen3-TTS models."""
    tts_paths = folder_paths.get_folder_paths("tts")
    if tts_paths:
        base_path = Path(tts_paths[0])
    else:
        base_path = Path(folder_paths.models_dir) / "tts"

    qwen3tts_dir = base_path / "Qwen3TTS"
    qwen3tts_dir.mkdir(parents=True, exist_ok=True)
    return qwen3tts_dir


class Qwen3TTSModelHandler(torch.nn.Module):
    """Register both module trees, including the non-Module tokenizer wrapper."""

    def __init__(self, tts):
        super().__init__()
        self.tts = tts.model
        self.codec = tts.model.speech_tokenizer.model


class Qwen3TTSLoader:
    """Handles loading and caching of Qwen3-TTS models."""

    @staticmethod
    def load_model(
        model_name: str,
        device: str = "cuda",
        dtype: str = "bfloat16",
        attn_impl: str = "sdpa",
        force_reload: bool = False,
        managed: bool = False,
    ) -> Any:
        """
        Load a Qwen3-TTS model, downloading if necessary.

        Args:
            model_name: Name of the model to load
            device: Device to load the model on
            dtype: Data type for model weights
            attn_impl: Attention implementation to use
            force_reload: Force reload even if cached
            managed: Stage inference weights on CPU for placement by ComfyUI.

        Returns:
            Loaded Qwen3TTSModel instance
        """
        cache_key = f"{model_name}_{device}_{dtype}_{attn_impl}"

        cache = _INFERENCE_MODELS if managed else LOADED_MODELS_CACHE
        if not force_reload and cache_key in cache:
            logger.info(f"Using cached Qwen3-TTS model: {model_name}")
            return cache[cache_key]

        # Get model info
        model_info = AVAILABLE_QWEN3TTS_MODELS.get(model_name)
        if not model_info:
            raise ValueError(
                f"Model '{model_name}' not found. "
                f"Available: {list(AVAILABLE_QWEN3TTS_MODELS.keys())}"
            )

        model_path = None

        if model_info["type"] == "local":
            model_path = model_info["path"]
            logger.info(f"Loading local model from: {model_path}")
        elif model_info["type"] == "official":
            models_dir = get_qwen3tts_models_dir()
            model_path = models_dir / model_name

            # Check if model exists
            config_file = model_path / "config.json"
            if not config_file.exists():
                logger.info(
                    f"Downloading model '{model_name}' from {model_info['repo_id']}..."
                )
                _om.guarded_hf_call(snapshot_download, 
                    repo_id=model_info["repo_id"],
                    local_dir=str(model_path),
                    local_dir_use_symlinks=False,
                )

            model_path = str(model_path)

        if not model_path:
            raise RuntimeError(f"Could not determine path for model '{model_name}'")

        # Map dtype string to torch dtype
        dtype_map = {
            "bfloat16": torch.bfloat16,
            "float16": torch.float16,
            "float32": torch.float32,
        }
        torch_dtype = dtype_map.get(dtype, torch.bfloat16)

        logger.info(f"Loading Qwen3-TTS model: {model_name}")
        logger.info(f"  Device: {device}, Dtype: {dtype}, Attention: {attn_impl}")

        if managed:
            # Budget the two local weight sets before staging either one.
            weights = []
            for directory in (Path(model_path), Path(model_path) / "speech_tokenizer"):
                files = list(directory.glob("*.safetensors")) or list(directory.glob("*.bin"))
                weights.extend(file.stat().st_size for file in files if file.is_file())
            if weights:
                output_scale = 2 if torch_dtype == torch.float32 else 1
                _om.check_allocation(sum(weights) * output_scale + max(weights), "cpu",
                                     "Qwen3-TTS synthesis and speech tokenizer staging")

        # Import and load the model
        from qwen_tts import Qwen3TTSModel

        model = _om.guarded_hf_call(Qwen3TTSModel.from_pretrained, 
            model_path,
            device_map="cpu" if managed else device,
            dtype=torch_dtype,
            attn_implementation=attn_impl,
        )

        # Cache the model
        cache[cache_key] = model
        logger.info(f"Model '{model_name}' loaded successfully")

        return model

    @staticmethod
    def unload_model(model_name: str):
        """Unload a model from cache."""
        for cache in (LOADED_MODELS_CACHE, _INFERENCE_MODELS):
            for key in list(cache):
                if key.startswith(model_name):
                    cache.pop(key, None)
        gc.collect()
        if torch.cuda.is_available():
            _om.guarded_cuda_empty_cache()


class Qwen3TTSTokenizerLoader:
    """Handles loading and caching of Qwen3-TTS tokenizers."""

    @staticmethod
    def load_tokenizer(
        tokenizer_name: str,
        device: str = "cuda",
        force_reload: bool = False,
    ) -> Any:
        """
        Load a Qwen3-TTS tokenizer, downloading if necessary.

        Args:
            tokenizer_name: Name of the tokenizer to load
            device: Device to load the tokenizer on
            force_reload: Force reload even if cached

        Returns:
            Loaded Qwen3TTSTokenizer instance
        """
        cache_key = f"{tokenizer_name}_{device}"

        if not force_reload and cache_key in LOADED_TOKENIZERS_CACHE:
            logger.info(f"Using cached tokenizer: {tokenizer_name}")
            return LOADED_TOKENIZERS_CACHE[cache_key]

        # Get tokenizer info
        tokenizer_info = AVAILABLE_TOKENIZERS.get(tokenizer_name)
        if not tokenizer_info:
            raise ValueError(
                f"Tokenizer '{tokenizer_name}' not found. "
                f"Available: {list(AVAILABLE_TOKENIZERS.keys())}"
            )

        tokenizer_path = None

        if tokenizer_info["type"] == "local":
            tokenizer_path = tokenizer_info["path"]
            logger.info(f"Loading local tokenizer from: {tokenizer_path}")
        elif tokenizer_info["type"] == "official":
            models_dir = get_qwen3tts_models_dir()
            tokenizer_path = models_dir / tokenizer_name

            # Check if tokenizer exists
            config_file = tokenizer_path / "config.json"
            if not config_file.exists():
                logger.info(
                    f"Downloading tokenizer '{tokenizer_name}' "
                    f"from {tokenizer_info['repo_id']}..."
                )
                _om.guarded_hf_call(snapshot_download, 
                    repo_id=tokenizer_info["repo_id"],
                    local_dir=str(tokenizer_path),
                    local_dir_use_symlinks=False,
                )

            tokenizer_path = str(tokenizer_path)

        if not tokenizer_path:
            raise RuntimeError(
                f"Could not determine path for tokenizer '{tokenizer_name}'"
            )

        logger.info(f"Loading Qwen3-TTS tokenizer: {tokenizer_name}")

        # Import and load the tokenizer
        from qwen_tts import Qwen3TTSTokenizer

        tokenizer = _om.guarded_hf_call(Qwen3TTSTokenizer.from_pretrained, 
            tokenizer_path,
            device=device,
        )

        # Cache the tokenizer
        LOADED_TOKENIZERS_CACHE[cache_key] = tokenizer
        logger.info(f"Tokenizer '{tokenizer_name}' loaded successfully")

        return tokenizer

    @staticmethod
    def unload_tokenizer(tokenizer_name: str):
        """Unload a tokenizer from cache."""
        keys_to_remove = [
            k for k in LOADED_TOKENIZERS_CACHE if k.startswith(tokenizer_name)
        ]
        for key in keys_to_remove:
            del LOADED_TOKENIZERS_CACHE[key]
        gc.collect()
        if torch.cuda.is_available():
            _om.guarded_cuda_empty_cache()
