"""Scoped ComfyUI placement for the inference nodes only."""

from dataclasses import replace
from functools import wraps


def move_prompt(items, device):
    """Copy the prompt, keeping cached outputs independent of the next device."""
    return [
        replace(
            item,
            ref_code=None if item.ref_code is None else item.ref_code.detach().to(device, copy=True),
            ref_spk_embedding=item.ref_spk_embedding.detach().to(device, copy=True),
        )
        for item in items
    ]


def _set_device(tts, device):
    # These are plain Python wrappers, so Module.to() cannot update them.
    tts.device = device
    tts.model.speech_tokenizer.device = device


def managed_inference(fn):
    """Reload on each consumer, even if ComfyUI skips the loader on a cache hit."""
    @wraps(fn)
    def run(self, model, *args, **kwargs):
        if not model or "model" not in model or "_patcher" not in model:
            return fn(self, model, *args, **kwargs)

        from comfy import model_management as mm

        patcher = model["_patcher"]
        tts = model["model"]
        try:
            mm.load_models_gpu([patcher], force_full_load=True)
            _set_device(tts, patcher.load_device)
            return fn(self, model, *args, **kwargs)
        finally:
            # A transfer may fail before the manager records the new model.
            try:
                if patcher in mm.loaded_models():
                    mm.unload_model_and_clones(patcher, all_devices=True)
                else:
                    # A raw .cpu() leaves stale ModelPatcher bookkeeping after a partial load.
                    patcher.detach()
            finally:
                # A per-generation tensor in the talker is not a registered buffer.
                talker = getattr(tts.model, "talker", None)
                for name in ("rope_deltas", "_progress_callback", "_max_new_tokens"):
                    if hasattr(talker, name):
                        setattr(talker, name, None)
                _set_device(tts, patcher.offload_device)

    return run
