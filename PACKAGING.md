# comfyui-fl-qwen3tts-offline 1.1.0

## 1.1.1 · 2026-12-21

推理模型和语音编解码器由 ComfyUI 统一装卸，提示词张量在 CPU 缓存。训练路径独立。12 Hz 路径支持离线环境中的 Transformers 5。

ComfyUI manages inference weights and the speech codec together. Prompt tensors stay on the CPU between calls. Training keeps a separate cache. The offline build adapts the 12 Hz inference path for Transformers 5.

[PR #2](https://github.com/allenflux/comfyui-fl-qwen3tts-offline/pull/2) · [Merge 34c420e8](https://github.com/allenflux/comfyui-fl-qwen3tts-offline/commit/34c420e831a54aa1b0c30afc82d50d1ae2199666)

基于 1.0.9 版本的离线包，源包 SHA-256 为 `e4344043ad3200d0fcf0db03f0035bf5dfecad812e661434565495ddb4939d74`。保留节点 ID、工作流参数、依赖与许可证。使用 Linux x86_64、CPython 3.12 和 ComfyUI 0.48.1，安装选项 `--mode local --no-deps --exit-on-fail`。

## 内存预检

按类型提升和输出缓冲区宽度估算 cat 和 stack，按填充值推断 full 的默认类型。repeat_interleave 按实际重复总量和每项元素数计算。沿用原来 64 MiB 的预检门槛和 ComfyUI 的内存检查接口。预检针对输出张量，不涵盖所有算子的内部临时空间。

补丁在 2.5 GiB 无网络 CPU 容器通过类型、输出尺寸、拒绝与恢复回归。每个适用模块覆盖 9 个生产阈值边界，超预算场景用拦截后端验证。GPU 异步路径只做接口检查。最终 ZIP 的 SHA-256、单包断网启动、注册核验与签名状态见按版本配套的外部发布记录。未单独承诺所有业务模型推理均通过。

## 上一版打包记录

# Packaging & Hardening Summary — `comfyui-fl-qwen3tts-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-fl-qwen3tts-offline` |
| Version | `1.0.8` |
| PublisherId | `allenflux` |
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

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `1.0.7`。包内有目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。

## Upstream license evidence

The upstream project's pinned `pyproject.toml` declares Apache-2.0. The original upstream files are reproduced without changes below. The source tree lists no standalone root license notice. See the [official source commit](https://github.com/filliptm/ComfyUI-FL-Qwen3TTS/tree/e7bce0241c2d5ba157f95dad4fbe56bc68808068) and [Apache 2.0 license terms](https://www.apache.org/licenses/LICENSE-2.0.txt).

| Archived declaration or documentation | Pinned public source | SHA-256 |
| --- | --- | --- |
| `UPSTREAM-NOTICES/README.md` | [Upstream file](https://raw.githubusercontent.com/filliptm/ComfyUI-FL-Qwen3TTS/e7bce0241c2d5ba157f95dad4fbe56bc68808068/README.md) | `a7b4d7f13a1e924d8d8e345b71b1afc07b2f5d46095379d1a0cc45847f859bef` |
| `UPSTREAM-NOTICES/pyproject.toml` | [Upstream file](https://raw.githubusercontent.com/filliptm/ComfyUI-FL-Qwen3TTS/e7bce0241c2d5ba157f95dad4fbe56bc68808068/pyproject.toml) | `4e553f6b02cf26a8a6ec3f9bd8e15b90b64e92e929959f82a4a1cff3a2de62f0` |
| `LICENSE` | [Upstream file](https://www.apache.org/licenses/LICENSE-2.0.txt) | `cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30` |
| `UPSTREAM-NOTICES/Qwen3-TTS-LICENSE` | [Upstream file](https://raw.githubusercontent.com/QwenLM/Qwen3-TTS/022e286b98fbec7e1e916cb940cdf532cd9f488e/LICENSE) | `a44a6081c73ad75f0255bb2bb5cab74ef1829565a895a24e53a4f11290ab7655` |
| `UPSTREAM-NOTICES/Meta-EnCodec-LICENSE` | [Upstream file](https://raw.githubusercontent.com/facebookresearch/encodec/0e2d0aed29362c8e8f52494baf3e6f99056b214f/LICENSE) | `cf9b17822d1fcd4ff32ccbe14183386fb3adf6f2ff92dc184130823f7fc28173` |
| `UPSTREAM-NOTICES/OpenAI-Whisper-LICENSE` | [Upstream file](https://raw.githubusercontent.com/openai/whisper/86098128c0b4f24f0e2aa2994de830614b474227/LICENSE) | `b5d65a59060e68c4ff940e1eddfa6f94b2d68fdf58ed7f4dd57721c997e35e9d` |

The existing Phil Wang MIT notice remains embedded in core_vq.py. These two bundled file hashes match the official Qwen tree, and the filter also matches OpenAI Whisper.

- [Pinned Git blob](https://api.github.com/repos/QwenLM/Qwen3-TTS/contents/qwen_tts/core/tokenizer_25hz/vq/core_vq.py?ref=022e286b98fbec7e1e916cb940cdf532cd9f488e) `6a793c2d581e9ff705066d801f9912c14c3b07f0`
- [Pinned Git blob](https://api.github.com/repos/QwenLM/Qwen3-TTS/contents/qwen_tts/core/tokenizer_25hz/vq/assets/mel_filters.npz?ref=022e286b98fbec7e1e916cb940cdf532cd9f488e) `28ea26909dbdfd608aef67afc4d74d7961ae4bb6`
- [Pinned Git blob](https://api.github.com/repos/openai/whisper/contents/whisper/assets/mel_filters.npz?ref=86098128c0b4f24f0e2aa2994de830614b474227) `28ea26909dbdfd608aef67afc4d74d7961ae4bb6`

This repackaging updates Registry metadata and preserves the source attribution. Runtime and model verification are pending.

## Registry 1.0.9

训练输出目录的界面默认值使用可迁移的相对路径，执行时限定在 ComfyUI 输出目录内。

使用 Linux amd64 断网 CPU 容器验证节点注册和清单。RTX 5090 模型工作流留待设备验证。

## Security Hardening (1.1.2, 2026-12-26)

- Replaced unbounded `urllib.request.urlopen(x).read()` in `qwen3_tts_model.py` and `qwen3_tts_tokenizer.py` with SSRF-guarded bounded downloads (20s socket / 90s wall-clock / 128 MiB cap).
