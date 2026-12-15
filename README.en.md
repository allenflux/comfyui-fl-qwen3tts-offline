# FL Qwen3TTS

[简体中文](README.md) · English

## About

Synthesize dialogue with Qwen3-TTS, design voices from text or build reusable voice prompts from reference recordings.

**Features**

- Choose a preset voice, describe one or use a reference recording
- Create reusable voice prompts
- Set language, sampling temperature and repetition penalty

<details>
<summary>Supported options for common parameters</summary>

- [FL Qwen3 TTS Voice Clone](docs-en/ports-01.md#node-7) · `language`  
  `Chinese` · `English` · `Japanese` · `Korean` · `German` · `French` · `Russian` · `Portuguese` · `Spanish` · `Italian`

</details>

<a name="catalog"></a>

[Browse all 10 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Synthesize dialogue from a voice sample</summary>

Nodes · [FL Qwen3 TTS Voice Clone Prompt](docs-en/ports-01.md#node-8) · [FL Qwen3 TTS Voice Clone](docs-en/ports-01.md#node-7)

![Synthesize dialogue from a voice sample (Chinese diagram)](docs-cn/art/workflow.svg)

![FL Qwen3 TTS Voice Clone Prompt wiring diagram](docs-cn/art/node-008.svg)

</details>

<details>
<summary>Compare voice design, cloning and preset voices</summary>

![Compare voice design, cloning and preset voices](assets/image.png)

</details>

## ComfyUI workflow

Start with [FL Qwen3 TTS Voice Clone Prompt](docs-en/ports-01.md#node-8).

1. Prepare a reference recording.
2. Build a voice prompt.
3. Enter the new dialogue.
4. Synthesize the character’s speech.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-fl-qwen3tts-offline@1.1.0 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `FL Qwen3 TTS Voice Clone`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [Original documentation](README.md#original)
