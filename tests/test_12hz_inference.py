"""Exercise the bundled Qwen3 talker and speech decoder without weight downloads."""
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
with patch.object(sys, "path", [str(ROOT / "src"), *sys.path]):
    from qwen_tts._audio import mel, resample
    from qwen_tts.core.models.modeling_qwen3_tts import Qwen3TTSConfig, Qwen3TTSForConditionalGeneration
    from qwen_tts.core.tokenizer_12hz.modeling_qwen3_tts_tokenizer_v2 import (
        Qwen3TTSTokenizerV2Decoder, Qwen3TTSTokenizerV2DecoderConfig,
    )
    from qwen_tts.core.tokenizer_25hz.vq.whisper_encoder import mel_filters


class LocalInferenceTest(unittest.TestCase):
    def test_slaney_filters_and_resampling(self):
        for count in (80, 128):
            actual = torch.from_numpy(mel(16000, 400, count))
            torch.testing.assert_close(actual, mel_filters("cpu", count), rtol=1e-5, atol=1e-7)
        audio = resample(np.zeros(16000, dtype=np.float32), 16000, 24000)
        self.assertEqual(audio.shape, (24000,))
        self.assertTrue(np.isfinite(audio).all())

    @torch.no_grad()
    def test_tiny_talker_codes_and_waveform(self):
        torch.manual_seed(123)
        shape = dict(num_hidden_layers=1, hidden_size=32, num_attention_heads=4,
                     num_key_value_heads=4, intermediate_size=64)
        params = dict(**shape, head_dim=8, vocab_size=4352, num_code_groups=3, max_position_embeddings=64)
        talker = dict(**params, text_vocab_size=160, text_hidden_size=32, code_predictor_config=params.copy(),
                      rope_scaling={"rope_type":"default", "mrope_section":[1,1,2], "interleaved":False},
                      spk_id={}, codec_language_id={})
        config = Qwen3TTSConfig(talker_config=talker, tts_model_type="custom_voice",
                                tts_bos_token_id=32, tts_pad_token_id=33, tts_eos_token_id=34,
                                speaker_encoder_config={"sample_rate":24000})
        model = Qwen3TTSForConditionalGeneration(config).eval()
        codec = Qwen3TTSTokenizerV2Decoder(Qwen3TTSTokenizerV2DecoderConfig(
            **shape, latent_dim=32, codebook_size=4352, codebook_dim=32, num_quantizers=3,
            upsampling_ratios=(2,), upsample_rates=(2, 2), decoder_dim=32,
        )).eval()
        codes, _ = model.generate(input_ids=[torch.arange(12)[None, :]], languages=["auto"], max_new_tokens=4)
        self.assertEqual(codes[0].shape[-1], 3)
        wave = codec(codes[0].T.unsqueeze(0))
        self.assertEqual(wave.shape[:2], (1, 1))
        self.assertGreater(wave.numel(), 0)
        self.assertTrue(torch.isfinite(wave).all())


if __name__ == "__main__":
    unittest.main()
