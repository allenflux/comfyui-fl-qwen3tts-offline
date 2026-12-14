<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="FL Qwen3TTS · 用参考语音为角色合成新台词"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a></p>

使用 Qwen3-TTS 按指定音色合成语音，也可用文字设计声音或从参考音频构建音色提示。需要反复录制同一角色的台词时，可复用音色提示并更换文本。

## 使用示例

![准备参考语音 → 构建音色提示 → 输入新台词 → 合成角色配音](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.1.0**　·　**10** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-fl-qwen3tts-offline@1.1.0 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **FL Qwen3 TTS Audio Decode**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Qwen3 TTS Audio Decode](docs-cn/ports-01.md#node-1) | `FL_Qwen3TTS_AudioDecode` | 2 / 0 | `AUDIO` |
| [FL Qwen3 TTS Audio Encode](docs-cn/ports-01.md#node-2) | `FL_Qwen3TTS_AudioEncode` | 2 / 0 | `QWEN3TTS_AUDIO_CODES` |
| [FL Qwen3 TTS Custom Voice](docs-cn/ports-01.md#node-3) | `FL_Qwen3TTS_CustomVoice` | 10 / 1 | `AUDIO` |
| [FL Qwen3 TTS Model Loader](docs-cn/ports-01.md#node-4) | `FL_Qwen3TTS_ModelLoader` | 5 / 0 | `QWEN3TTS_MODEL` |
| [FL Qwen3 TTS Tokenizer Loader](docs-cn/ports-01.md#node-5) | `FL_Qwen3TTS_TokenizerLoader` | 3 / 0 | `QWEN3TTS_TOKENIZER` |
| [FL Qwen3 TTS Transcribe](docs-cn/ports-01.md#node-6) | `FL_Qwen3TTS_Transcribe` | 3 / 1 | `STRING` |
| [FL Qwen3 TTS Voice Clone](docs-cn/ports-01.md#node-7) | `FL_Qwen3TTS_VoiceClone` | 11 / 2 | `AUDIO` |
| [FL Qwen3 TTS Voice Clone Prompt](docs-cn/ports-01.md#node-8) | `FL_Qwen3TTS_VoiceClonePrompt` | 3 / 1 | `VOICE_CLONE_PROMPT` |
| [FL Qwen3 TTS Voice Design](docs-cn/ports-01.md#node-9) | `FL_Qwen3TTS_VoiceDesign` | 10 / 0 | `AUDIO` |
| [FL Qwen3 TTS Training UI](docs-cn/ports-01.md#node-10) | `FL_Qwen3TTS_TrainingUI` | 7 / 7 | `STRING` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-fl-qwen3tts-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-FL-Qwen3TTS](https://github.com/filliptm/ComfyUI-FL-Qwen3TTS.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`0` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `16` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `4` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
