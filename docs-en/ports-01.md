# FL Qwen3TTS · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FL_Qwen3TTS_AudioDecode` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Audio Decode · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |
| Required | `audio_codes` | `QWEN3TTS_AUDIO_CODES` | — |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-2"></a>

### FL Qwen3 TTS Audio Encode

Workflow ID `FL_Qwen3TTS_AudioEncode` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Audio Encode · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |
| Required | `audio` | `AUDIO` | Audio |
| Output 1 | `audio_codes` | `QWEN3TTS_AUDIO_CODES` | — |

<a name="node-3"></a>

### FL Qwen3 TTS Custom Voice

Workflow ID `FL_Qwen3TTS_CustomVoice` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Custom Voice · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `QWEN3TTS_MODEL` | — |
| Required | `text` | `STRING` | Text |
| Required | `speaker` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `top_k` | `INT` | 1 to 200 |
| Required | `top_p` | `FLOAT` | 0.1 to 1.0 |
| Required | `temperature` | `FLOAT` | 0.1 to 2.0 |
| Required | `repetition_penalty` | `FLOAT` | 1.0 to 2.0 |
| Required | `max_new_tokens` | `INT` | 128 to 8192 |
| Required | `seed` | `INT` | Integer |
| Optional | `instruct` | `STRING` | Text |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-4"></a>

### FL Qwen3 TTS Model Loader

Workflow ID `FL_Qwen3TTS_ModelLoader` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Model Loader · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_variant` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | Dropdown |
| Required | `dtype` | `COMBO` | `bfloat16` / `float16` / `float32` |
| Required | `attention` | `COMBO` | Dropdown |
| Required | `force_reload` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `QWEN3TTS_MODEL` | — |

<a name="node-5"></a>

### FL Qwen3 TTS Tokenizer Loader

Workflow ID `FL_Qwen3TTS_TokenizerLoader` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Tokenizer Loader · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tokenizer_version` | `COMBO` | Dropdown |
| Required | `device` | `COMBO` | Dropdown |
| Required | `force_reload` | `BOOLEAN` | Boolean |
| Output 1 | `tokenizer` | `QWEN3TTS_TOKENIZER` | — |

<a name="node-6"></a>

### FL Qwen3 TTS Transcribe

Workflow ID `FL_Qwen3TTS_Transcribe` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Transcribe · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio` | `AUDIO` | Audio |
| Required | `model` | `COMBO` | Dropdown |
| Required | `language` | `COMBO` | Dropdown |
| Optional | `device` | `COMBO` | `auto` / `cuda` / `cpu` |
| Output 1 | `transcription` | `STRING` | Text |

<a name="node-7"></a>

### FL Qwen3 TTS Voice Clone

Workflow ID `FL_Qwen3TTS_VoiceClone` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Clone · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `QWEN3TTS_MODEL` | — |
| Required | `text` | `STRING` | Text |
| Required | `ref_audio` | `AUDIO` | Audio |
| Required | `language` | `COMBO` | Dropdown |
| Required | `x_vector_only_mode` | `BOOLEAN` | Boolean |
| Required | `top_k` | `INT` | 1 to 200 |
| Required | `top_p` | `FLOAT` | 0.1 to 1.0 |
| Required | `temperature` | `FLOAT` | 0.1 to 2.0 |
| Required | `repetition_penalty` | `FLOAT` | 1.0 to 2.0 |
| Required | `max_new_tokens` | `INT` | 128 to 8192 |
| Required | `seed` | `INT` | Integer |
| Optional | `ref_text` | `STRING` | Text |
| Optional | `voice_clone_prompt` | `VOICE_CLONE_PROMPT` | — |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-8"></a>

### FL Qwen3 TTS Voice Clone Prompt

Workflow ID `FL_Qwen3TTS_VoiceClonePrompt` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Clone Prompt · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `QWEN3TTS_MODEL` | — |
| Required | `ref_audio` | `AUDIO` | Audio |
| Required | `x_vector_only_mode` | `BOOLEAN` | Boolean |
| Optional | `ref_text` | `STRING` | Text |
| Output 1 | `voice_clone_prompt` | `VOICE_CLONE_PROMPT` | — |

<a name="node-9"></a>

### FL Qwen3 TTS Voice Design

Workflow ID `FL_Qwen3TTS_VoiceDesign` · Menu `FL/Qwen3TTS`

![FL Qwen3 TTS Voice Design · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `QWEN3TTS_MODEL` | — |
| Required | `text` | `STRING` | Text |
| Required | `voice_description` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `top_k` | `INT` | 1 to 200 |
| Required | `top_p` | `FLOAT` | 0.1 to 1.0 |
| Required | `temperature` | `FLOAT` | 0.1 to 2.0 |
| Required | `repetition_penalty` | `FLOAT` | 1.0 to 2.0 |
| Required | `max_new_tokens` | `INT` | 128 to 8192 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `audio` | `AUDIO` | Audio |

<a name="node-10"></a>

### FL Qwen3 TTS Training UI

Workflow ID `FL_Qwen3TTS_TrainingUI` · Menu `FL/Qwen3TTS/Training`

![FL Qwen3 TTS Training UI · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `tokenizer_name` | `COMBO` | Dropdown |
| Required | `audio_folder` | `STRING` | Text |
| Required | `output_dir` | `STRING` | Text |
| Required | `speaker_name` | `STRING` | Text |
| Required | `language` | `COMBO` | Dropdown |
| Required | `test_text` | `STRING` | Text |
| Optional | `num_epochs` | `INT` | 1 to 100 |
| Optional | `validate_every` | `INT` | 1 to 10 |
| Optional | `learning_rate` | `FLOAT` | 1e-07 to 0.001 |
| Optional | `batch_size` | `INT` | 1 to 32 |
| Optional | `gradient_accumulation_steps` | `INT` | 1 to 64 |
| Optional | `weight_decay` | `FLOAT` | 0.0 to 0.1 |
| Optional | `grad_clip` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `checkpoint_path` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md)
