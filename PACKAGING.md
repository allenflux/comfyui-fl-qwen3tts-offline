# Packaging & Hardening Summary — `comfyui-fl-qwen3tts-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-fl-qwen3tts-offline` |
| Version | `1.0.6` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/filliptm/ComfyUI-FL-Qwen3TTS.git` (`unknown`) |
| Python Files Modified | `9` / `37` |
| OOM Preflight Call Sites Guarded | `0` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `16` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `4` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
