# FL Qwen3TTS · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### FL/Qwen3TTS

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Qwen3 TTS Audio Decode](ports-01.md#node-1) | `FL_Qwen3TTS_AudioDecode` | 2 / 0 | `AUDIO` |
| [FL Qwen3 TTS Audio Encode](ports-01.md#node-2) | `FL_Qwen3TTS_AudioEncode` | 2 / 0 | `QWEN3TTS_AUDIO_CODES` |
| [FL Qwen3 TTS Custom Voice](ports-01.md#node-3) | `FL_Qwen3TTS_CustomVoice` | 10 / 1 | `AUDIO` |
| [FL Qwen3 TTS Model Loader](ports-01.md#node-4) | `FL_Qwen3TTS_ModelLoader` | 5 / 0 | `QWEN3TTS_MODEL` |
| [FL Qwen3 TTS Tokenizer Loader](ports-01.md#node-5) | `FL_Qwen3TTS_TokenizerLoader` | 3 / 0 | `QWEN3TTS_TOKENIZER` |
| [FL Qwen3 TTS Transcribe](ports-01.md#node-6) | `FL_Qwen3TTS_Transcribe` | 3 / 1 | `STRING` |
| [FL Qwen3 TTS Voice Clone](ports-01.md#node-7) | `FL_Qwen3TTS_VoiceClone` | 11 / 2 | `AUDIO` |
| [FL Qwen3 TTS Voice Clone Prompt](ports-01.md#node-8) | `FL_Qwen3TTS_VoiceClonePrompt` | 3 / 1 | `VOICE_CLONE_PROMPT` |
| [FL Qwen3 TTS Voice Design](ports-01.md#node-9) | `FL_Qwen3TTS_VoiceDesign` | 10 / 0 | `AUDIO` |

<a name="group-2"></a>

### FL/Qwen3TTS/Training

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Qwen3 TTS Training UI](ports-01.md#node-10) | `FL_Qwen3TTS_TrainingUI` | 7 / 7 | `STRING` |
