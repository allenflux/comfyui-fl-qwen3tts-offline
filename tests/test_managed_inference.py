"""Run with ComfyUI on PYTHONPATH. No model weights or downloads required."""
from dataclasses import dataclass
import importlib
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import numpy as np
import torch
from comfy import model_management as mm


ROOT = Path(__file__).resolve().parents[1]


def package(name, path):
    module = ModuleType(name)
    module.__path__ = [str(path)]
    return module


@dataclass
class Prompt:
    ref_code: torch.Tensor | None
    ref_spk_embedding: torch.Tensor


class TinyTTS:
    def __init__(self):
        self.model = torch.nn.Linear(2, 2)
        self.model.tts_model_type = "base"
        self.model.speech_tokenizer = SimpleNamespace(
            model=torch.nn.Linear(1, 2), device=torch.device("cpu")
        )
        self.device = torch.device("cpu")

    def create_voice_clone_prompt(self, **kwargs):
        return [Prompt(torch.ones(3, device=self.device), torch.ones(1, device=self.device))]


class InferenceTest(unittest.TestCase):
    def test_same_device_prompt_does_not_alias_cached_tensors(self):
        with patch.dict(sys.modules, {
            "_tts": package("_tts", ROOT),
            "_tts.modules": package("_tts.modules", ROOT / "modules"),
        }):
            move_prompt = importlib.import_module("_tts.modules.inference").move_prompt
        item = Prompt(torch.ones(2), torch.ones(2, requires_grad=True))
        copied, = move_prompt([item], "cpu")
        copied.ref_code.zero_()
        copied.ref_spk_embedding.zero_()
        self.assertTrue(item.ref_code.all() and item.ref_spk_embedding.all())
        self.assertFalse(copied.ref_spk_embedding.requires_grad)

    def test_partial_transfer_and_cancel_clear_patcher_and_talker(self):
        from comfy.model_patcher import ModelPatcher
        with patch.dict(sys.modules, {
            "_tts": package("_tts", ROOT),
            "_tts.modules": package("_tts.modules", ROOT / "modules"),
        }):
            managed = importlib.import_module("_tts.modules.inference").managed_inference
            handler = importlib.import_module("_tts.modules.loader").Qwen3TTSModelHandler
        before = mm.loaded_models()
        tts = TinyTTS()
        tts.model.talker = SimpleNamespace(rope_deltas=None)
        cpu = torch.device("cpu")
        patcher = ModelPatcher(handler(tts), cpu, cpu)
        info = {"model": tts, "_patcher": patcher}

        @managed
        def run(_self, model):
            self.assertIn(patcher, mm.loaded_models())
            tts.model.talker.rope_deltas = torch.ones(1)
            tts.model.talker._progress_callback = Mock()
            raise mm.InterruptProcessingException()

        def partial(*args, **kwargs):
            patcher.model.model_loaded_weight_memory = 256
            raise RuntimeError("partial transfer")

        with patch.object(mm, "load_models_gpu", side_effect=partial):
            with self.assertRaisesRegex(RuntimeError, "partial transfer"):
                run(None, info)
        self.assertEqual(patcher.loaded_size(), 0)
        with self.assertRaises(mm.InterruptProcessingException):
            run(None, info)
        self.assertIsNone(tts.model.talker.rope_deltas)
        self.assertIsNone(tts.model.talker._progress_callback)
        self.assertEqual(mm.loaded_models(), before)

    def test_training_and_managed_caches_are_independent(self):
        factory = Mock(side_effect=lambda path, **kwargs: TinyTTS())
        with patch.dict(sys.modules, {
            "_tts": package("_tts", ROOT),
            "_tts.modules": package("_tts.modules", ROOT / "modules"),
            "qwen_tts": SimpleNamespace(Qwen3TTSModel=SimpleNamespace(from_pretrained=factory)),
        }):
            loader = importlib.import_module("_tts.modules.loader")
            loader.AVAILABLE_QWEN3TTS_MODELS["tiny"] = {"type": "local", "path": "tiny"}
            load = loader.Qwen3TTSLoader.load_model
            inference = load("tiny", managed=True)
            self.assertEqual(factory.call_args.kwargs["device_map"], "cpu")
            self.assertIs(load("tiny", managed=True), inference)
            training = load("tiny")
            self.assertIsNot(inference, training)
            self.assertEqual(factory.call_args.kwargs["device_map"], "cuda")
            self.assertIsNot(load("tiny", managed=True, force_reload=True), inference)
            self.assertIs(load("tiny"), training)
            loader.Qwen3TTSLoader.unload_model("tiny")
            self.assertFalse(loader._INFERENCE_MODELS)
            self.assertFalse(loader.LOADED_MODELS_CACHE)

    def test_prompt_reuse_and_cancel(self):
        # Import only the node modules. Never initialize web or training plugins.
        with patch.dict(sys.modules, {
            "_tts": package("_tts", ROOT),
            "_tts.modules": package("_tts.modules", ROOT / "modules"),
            "_tts.nodes": package("_tts.nodes", ROOT / "nodes"),
        }):
            loader = importlib.import_module("_tts.nodes.model_loader")
            prompts = importlib.import_module("_tts.nodes.voice_clone_prompt")
            clone = importlib.import_module("_tts.nodes.voice_clone")
        before = mm.loaded_models()
        tts = TinyTTS()
        target = mm.get_torch_device()
        with patch.object(loader.Qwen3TTSLoader, "load_model", return_value=tts) as load:
            info, = loader.FL_Qwen3TTS_ModelLoader().load_model(
                "tiny", str(target), "float32", "sdpa", False
            )
        self.assertTrue(load.call_args.kwargs["managed"])
        ref = {"waveform": torch.zeros(1, 1, 24000), "sample_rate": 24000}
        prompt, = prompts.FL_Qwen3TTS_VoiceClonePrompt().create_prompt(info, ref, False, "abc")
        self.assertEqual(tts.device.type, "cpu")
        self.assertEqual(prompt["prompt"][0].ref_spk_embedding.device.type, "cpu")

        def generate(voice_clone_prompt, **kwargs):
            self.assertEqual(tts.model.weight.device.type, target.type)
            self.assertEqual(tts.model.speech_tokenizer.model.weight.device.type, target.type)
            self.assertEqual(tts.model.speech_tokenizer.device.type, target.type)
            self.assertEqual(voice_clone_prompt[0].ref_code.device.type, target.type)
            self.assertIsNot(voice_clone_prompt[0], prompt["prompt"][0])
            return [np.ones(20, dtype=np.float32)], 24000

        tts.generate_voice_clone = generate
        node = clone.FL_Qwen3TTS_VoiceClone()
        args = (info, "test", None, "English", False, 10, 0.9, 0.9, 1.0, 100, 0)
        for _ in range(2):
            audio, = node.generate(*args, voice_clone_prompt=prompt)
            self.assertEqual(audio["waveform"].numel(), 20)
            self.assertEqual(prompt["prompt"][0].ref_code.device.type, "cpu")
        tts.generate_voice_clone = Mock(side_effect=KeyboardInterrupt)
        with self.assertRaises(KeyboardInterrupt):
            node.generate(*args, voice_clone_prompt=prompt)
        self.assertEqual(tts.model.weight.device.type, "cpu")
        self.assertEqual(tts.model.speech_tokenizer.model.weight.device.type, "cpu")
        self.assertEqual(mm.loaded_models(), before)


if __name__ == "__main__":
    unittest.main()
