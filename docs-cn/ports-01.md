# FL Qwen3TTS · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FL Qwen3 TTS Audio Decode](#node-1) | `FL_Qwen3TTS_AudioDecode` | 2 / 0 | `AUDIO` |
| [FL Qwen3 TTS Audio Encode](#node-2) | `FL_Qwen3TTS_AudioEncode` | 2 / 0 | `QWEN3TTS_AUDIO_CODES` |
| [FL Qwen3 TTS Custom Voice](#node-3) | `FL_Qwen3TTS_CustomVoice` | 10 / 1 | `AUDIO` |
| [FL Qwen3 TTS Model Loader](#node-4) | `FL_Qwen3TTS_ModelLoader` | 5 / 0 | `QWEN3TTS_MODEL` |
| [FL Qwen3 TTS Tokenizer Loader](#node-5) | `FL_Qwen3TTS_TokenizerLoader` | 3 / 0 | `QWEN3TTS_TOKENIZER` |
| [FL Qwen3 TTS Transcribe](#node-6) | `FL_Qwen3TTS_Transcribe` | 3 / 1 | `STRING` |
| [FL Qwen3 TTS Voice Clone](#node-7) | `FL_Qwen3TTS_VoiceClone` | 11 / 2 | `AUDIO` |
| [FL Qwen3 TTS Voice Clone Prompt](#node-8) | `FL_Qwen3TTS_VoiceClonePrompt` | 3 / 1 | `VOICE_CLONE_PROMPT` |
| [FL Qwen3 TTS Voice Design](#node-9) | `FL_Qwen3TTS_VoiceDesign` | 10 / 0 | `AUDIO` |
| [FL Qwen3 TTS Training UI](#node-10) | `FL_Qwen3TTS_TrainingUI` | 7 / 7 | `STRING` |

<a name="node-1"></a>

### FL Qwen3 TTS Audio Decode

工作流标识 `FL_Qwen3TTS_AudioDecode`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Audio Decode · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |
| 必填 | `audio_codes` | `QWEN3TTS_AUDIO_CODES` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-2"></a>

### FL Qwen3 TTS Audio Encode

工作流标识 `FL_Qwen3TTS_AudioEncode`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Audio Encode · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |
| 必填 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `audio_codes` | `QWEN3TTS_AUDIO_CODES` | — |

<a name="node-3"></a>

### FL Qwen3 TTS Custom Voice

工作流标识 `FL_Qwen3TTS_CustomVoice`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Custom Voice · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `QWEN3TTS_MODEL` | — |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `speaker` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `top_k` | `INT` | 1 ～ 200 |
| 必填 | `top_p` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `temperature` | `FLOAT` | 0.1 ～ 2.0 |
| 必填 | `repetition_penalty` | `FLOAT` | 1.0 ～ 2.0 |
| 必填 | `max_new_tokens` | `INT` | 128 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `instruct` | `STRING` | 文本 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-4"></a>

### FL Qwen3 TTS Model Loader

工作流标识 `FL_Qwen3TTS_ModelLoader`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Model Loader · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_variant` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `dtype` | `COMBO` | `bfloat16` / `float16` / `float32` |
| 必填 | `attention` | `COMBO` | 下拉选项 |
| 必填 | `force_reload` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `QWEN3TTS_MODEL` | — |

<a name="node-5"></a>

### FL Qwen3 TTS Tokenizer Loader

工作流标识 `FL_Qwen3TTS_TokenizerLoader`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Tokenizer Loader · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tokenizer_version` | `COMBO` | 下拉选项 |
| 必填 | `device` | `COMBO` | 下拉选项 |
| 必填 | `force_reload` | `BOOLEAN` | 布尔值 |
| 输出 1 | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |

<a name="node-6"></a>

### FL Qwen3 TTS Transcribe

工作流标识 `FL_Qwen3TTS_Transcribe`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Transcribe · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 可选 | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| 输出 1 | `transcription` | `STRING` | 文本 |

<a name="node-7"></a>

### FL Qwen3 TTS Voice Clone

工作流标识 `FL_Qwen3TTS_VoiceClone`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Clone · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `QWEN3TTS_MODEL` | — |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `ref_audio` | `AUDIO` | 音频 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `x_vector_only_mode` | `BOOLEAN` | 布尔值 |
| 必填 | `top_k` | `INT` | 1 ～ 200 |
| 必填 | `top_p` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `temperature` | `FLOAT` | 0.1 ～ 2.0 |
| 必填 | `repetition_penalty` | `FLOAT` | 1.0 ～ 2.0 |
| 必填 | `max_new_tokens` | `INT` | 128 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `ref_text` | `STRING` | 文本 |
| 可选 | `voice_clone_prompt` | `VOICE_CLONE_PROMPT` | — |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-8"></a>

### FL Qwen3 TTS Voice Clone Prompt

工作流标识 `FL_Qwen3TTS_VoiceClonePrompt`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Clone Prompt · 接线图](art/node-008.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `QWEN3TTS_MODEL` | — |
| 必填 | `ref_audio` | `AUDIO` | 音频 |
| 必填 | `x_vector_only_mode` | `BOOLEAN` | 布尔值 |
| 可选 | `ref_text` | `STRING` | 文本 |
| 输出 1 | `voice_clone_prompt` | `VOICE_CLONE_PROMPT` | — |

<a name="node-9"></a>

### FL Qwen3 TTS Voice Design

工作流标识 `FL_Qwen3TTS_VoiceDesign`　·　菜单 `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Design · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `QWEN3TTS_MODEL` | — |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `voice_description` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `top_k` | `INT` | 1 ～ 200 |
| 必填 | `top_p` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `temperature` | `FLOAT` | 0.1 ～ 2.0 |
| 必填 | `repetition_penalty` | `FLOAT` | 1.0 ～ 2.0 |
| 必填 | `max_new_tokens` | `INT` | 128 ～ 8192 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `audio` | `AUDIO` | 音频 |

<a name="node-10"></a>

### FL Qwen3 TTS Training UI

工作流标识 `FL_Qwen3TTS_TrainingUI`　·　菜单 `FL/Qwen3TTS/Training`

![FL Qwen3 TTS Training UI · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `tokenizer_name` | `COMBO` | 下拉选项 |
| 必填 | `audio_folder` | `STRING` | 文本 |
| 必填 | `output_dir` | `STRING` | 文本 |
| 必填 | `speaker_name` | `STRING` | 文本 |
| 必填 | `language` | `COMBO` | 下拉选项 |
| 必填 | `test_text` | `STRING` | 文本 |
| 可选 | `num_epochs` | `INT` | 1 ～ 100 |
| 可选 | `validate_every` | `INT` | 1 ～ 10 |
| 可选 | `learning_rate` | `FLOAT` | 1e-07 ～ 0.001 |
| 可选 | `batch_size` | `INT` | 1 ～ 32 |
| 可选 | `gradient_accumulation_steps` | `INT` | 1 ～ 64 |
| 可选 | `weight_decay` | `FLOAT` | 0.0 ～ 0.1 |
| 可选 | `grad_clip` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `checkpoint_path` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)
