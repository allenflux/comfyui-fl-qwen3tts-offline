"""Offline CPU-only VoiceDesign/codec smoke test. No audio is saved or played."""
import argparse
import gc
import importlib
import json
import os
from pathlib import Path
import sys
import time
from types import ModuleType
from unittest.mock import patch
import weakref

MODEL = "Qwen3-TTS-12Hz-1.7B-VoiceDesign"


def check(value, reason):
    if not value:
        raise RuntimeError(reason)


def log(stage, **data):
    print(json.dumps({"stage": stage, **data}, ensure_ascii=False), flush=True)


def offline(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto"}:
        raise RuntimeError("Network access is disabled during this test")
    if event == "open" and isinstance(args[0], (bytes, str)) and isinstance(args[2], int):
        if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT):
            if Path(os.fsdecode(args[0])).suffix.lower() in {".wav", ".flac", ".mp3", ".ogg", ".opus", ".aif", ".pcm", ".m4a"}:
                raise RuntimeError("Saving audio is disabled during this test")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=Path(__file__).parent / "staged")
    parser.add_argument("--comfy-root", type=Path, default=Path("/app/ComfyUI"))
    parser.add_argument("--model-dir", type=Path, help="Local VoiceDesign checkpoint directory")
    parser.add_argument("--threads", type=int, choices=range(1, 17), default=4)
    args = parser.parse_args()
    package = args.package.resolve()
    root = args.comfy_root.resolve()
    dirs = ([args.model_dir.resolve()] if args.model_dir else
            [root / "models" / prefix / "Qwen3TTS" / MODEL for prefix in ("tts", "")])
    location = next((p for p in dirs if (p / "config.json").is_file()), None)
    check(location, "Pass --model-dir pointing to a local VoiceDesign checkpoint")
    config = json.loads((location / "config.json").read_text())
    check(config.get("tts_model_type") == "voice_design", "Only the synthetic VoiceDesign model is allowed")
    check((package / "modules/inference.py").is_file(), "Expected the PR's integrated package")
    for d in (location, location / "speech_tokenizer"):
        check((d / "config.json").is_file() and any(d.glob("*.safetensors")),
              f"Local model config or safetensors missing in {d.name}")
    check((location / "generation_config.json").is_file(), "Missing generation_config.json")
    sys.argv = [sys.argv[0]]
    sys.dont_write_bytecode = True
    os.environ.update(CUDA_VISIBLE_DEVICES="", HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1",
                      HF_HUB_DISABLE_TELEMETRY="1", COMFYUI_OFFLINE_ALLOW_DOWNLOAD="0",
                      TOKENIZERS_PARALLELISM="false", OMP_NUM_THREADS=str(args.threads),
                      MKL_NUM_THREADS=str(args.threads))
    sys.addaudithook(offline)
    sys.path[:0] = [str(root), str(package / "src")]
    from comfy.cli_args import args as cli
    cli.cpu = True
    import torch
    from comfy import model_management as mm
    from comfy.model_patcher import ModelPatcher
    import transformers
    torch.set_num_threads(args.threads)
    cpu = torch.device("cpu")
    check(mm.get_torch_device().type == "cpu", "CPU-only execution is required")
    log("environment", transformers=transformers.__version__, torch=torch.__version__, device="cpu", threads=args.threads)
    # Load just the runtime modules. Do not start web or training extensions.
    for name, path in (("qwencheck", package), ("qwencheck.nodes", package / "nodes"),
                       ("qwencheck.modules", package / "modules")):
        module = ModuleType(name)
        module.__path__ = [str(path)]
        sys.modules[name] = module
    loader = importlib.import_module("qwencheck.nodes.model_loader")
    registry = importlib.import_module("qwencheck.modules.loader")
    design = importlib.import_module("qwencheck.nodes.voice_design")
    registry.AVAILABLE_QWEN3TTS_MODELS[MODEL] = {"type": "local", "path": str(location)}
    before = mm.loaded_models()
    started = time.perf_counter()
    log("load_start", model=MODEL)
    info, = loader.FL_Qwen3TTS_ModelLoader().load_model(MODEL, "cpu", "float32", "sdpa", False)
    tts = info["model"]
    check(Path(sys.modules["qwen_tts"].__file__).resolve().is_relative_to((package / "src").resolve()),
          "Expected the bundled Qwen implementation")
    check(registry.Qwen3TTSLoader.load_model(MODEL, device="cpu", dtype="float32", managed=True) is tts,
          "No inference cache hit")
    codec = tts.model.speech_tokenizer
    check(codec.get_model_type() == "qwen3_tts_tokenizer_12hz", "Expected a 12Hz speech codec")
    # The operational CPU path skips ModelPatcher. Attach a CPU-to-CPU patcher to
    # exercise the same real management code as an accelerator without using one.
    handler = loader.Qwen3TTSModelHandler(tts)
    check(all(p.device.type == "cpu" for p in handler.parameters()), "Expected all weights on CPU")
    patcher = ModelPatcher(handler, cpu, cpu)
    info["_patcher"] = patcher
    log("loaded", model_bytes=patcher.model_size(), codec=codec.get_model_type(),
        seconds=round(time.perf_counter() - started, 3))
    check(patcher.model_size() > 0, "Empty inference model")
    check(codec.model is handler.codec and tts.model is handler.tts, "Codec or model missing from patcher")

    # No speaker ID, reference recording, real person, or voice-clone path.
    node = design.FL_Qwen3TTS_VoiceDesign()
    inputs = (info, "Beep.", "A fictional electronic robot with a short, flat computer tone.",
              "English", 5, 0.95, 0.8, 1.05, 4, 42)
    def cancel(**kwargs):
        check(patcher in mm.loaded_models(), "Patcher was not registered before inference")
        raise mm.InterruptProcessingException()
    with patch.object(tts, "generate_voice_design", cancel):
        try:
            node.generate(*inputs)
        except mm.InterruptProcessingException:
            pass
        else:
            raise RuntimeError("Cancellation did not propagate")
    check(mm.loaded_models() == before and patcher.loaded_size() == 0, "Cancellation did not unload model")
    log("cancel_unloaded")
    decoded = []
    original_decode = codec.decode

    def observe_decode(encoded, *a, **kw):
        check(patcher in mm.loaded_models(), "Consumer failed to reacquire the managed model")
        codes = encoded[0]["audio_codes"]
        check(codes.device.type == "cpu" and 0 < codes.shape[0] <= 4, "Unexpected codec frames")
        result = original_decode(encoded, *a, **kw)
        decoded.append(list(codes.shape))
        return result

    started = time.perf_counter()
    with torch.inference_mode(), patch.object(codec, "decode", observe_decode):
        audio, = node.generate(*inputs)
    check(len(decoded) == 1, "Real codec did not run. Check the preceding generation exception.")
    wave = audio["waveform"]
    check(wave.device.type == "cpu" and wave.shape[:2] == (1, 1), "Unexpected waveform layout")
    check(audio["sample_rate"] == 24000 and 0 < wave.numel() < 24000, "Unexpected duration or sample rate")
    check(torch.isfinite(wave).all().item() and wave.abs().max().item() > 0, "Silent or nonfinite output")
    check(mm.loaded_models() == before and patcher.loaded_size() == 0, "Patcher remained loaded")
    check(tts.device == cpu and codec.device == cpu, "Wrapper devices not restored")
    check(all(p.device.type == "cpu" for p in handler.parameters()), "Weights did not return to CPU")
    log("synthesis_unloaded", code_shape=decoded[0], samples=wave.numel(), sample_rate=audio["sample_rate"],
        seconds=round(time.perf_counter() - started, 3))
    reference = weakref.ref(tts)
    del wave, audio, original_decode, observe_decode, cancel, inputs, node, info, patcher, handler, codec, tts
    gc.collect()
    check(reference() is None and not registry._INFERENCE_MODELS, "A strong cache reference retained the model")
    log("pass", device="cpu", synthetic_audio_written=False, inference_cache_released=True)


if __name__ == "__main__":
    main()
