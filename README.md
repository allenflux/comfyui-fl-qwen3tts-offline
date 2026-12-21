# FL Qwen3TTS

简体中文 · [English](README.en.md)

## 简介

使用 Qwen3-TTS 按指定音色合成语音，也可用文字设计声音或从参考音频构建音色提示。

**主要功能**

- 支持指定音色、文字设计音色和参考语音合成
- 提取可复用的音色提示
- 可调语言、采样温度与重复惩罚

<details>
<summary>常用参数的可选值</summary>

- [FL Qwen3 TTS Voice Clone](docs-cn/ports-01.md#node-7) · `language`  
  `Chinese` · `English` · `Japanese` · `Korean` · `German` · `French` · `Russian` · `Portuguese` · `Spanish` · `Italian`

</details>

<a name="catalog"></a>

[查看全部 10 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>用参考语音合成角色台词</summary>

相关节点　[FL Qwen3 TTS Voice Clone Prompt](docs-cn/ports-01.md#node-8) · [FL Qwen3 TTS Voice Clone](docs-cn/ports-01.md#node-7)

![用参考语音合成角色台词](docs-cn/art/workflow.svg)

![FL Qwen3 TTS Voice Clone Prompt 接线图](docs-cn/art/node-008.svg)

</details>

<details>
<summary>对比音色设计、克隆和预设语音</summary>

![对比音色设计、克隆和预设语音](assets/image.png)

</details>

## ComfyUI 工作流

在画布上添加 [FL Qwen3 TTS Voice Clone Prompt](docs-cn/ports-01.md#node-8)。

从参考录音构建音色提示，为同一个角色合成多句台词时，只需更换文本。也可以用文字描述音色，试听不同声音设计的效果。

## 离线包的模型管理 · 1.1.1

推理模型和语音编解码器由 ComfyUI 统一装卸，提示词张量在 CPU 缓存。训练路径独立。12 Hz 路径支持离线环境中的 Transformers 5。

12 Hz 的 VoiceDesign 支持本地模型。25 Hz、训练及读取远程音频有各自的依赖。

[PR #2](https://github.com/allenflux/comfyui-fl-qwen3tts-offline/pull/2)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-fl-qwen3tts-offline@1.1.1 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `FL Qwen3 TTS Voice Clone`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.49.0。

---

[打包说明](PACKAGING.md)

<a name="original"></a>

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
