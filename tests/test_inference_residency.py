"""CPU-capable real ModelPatcher lifecycle tests for ComfyUI 0.49."""
import importlib
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import Mock, patch

import numpy as np
import torch
from comfy import model_management as mm
from comfy.model_patcher import ModelPatcher

from test_managed_inference import Prompt, ROOT, TinyTTS, package


class ManagedPlacementTest(TestCase):
    def setUp(self):
        context = patch.dict(sys.modules, {
            "_tts": package("_tts", ROOT),
            "_tts.modules": package("_tts.modules", ROOT / "modules"),
            "_tts.nodes": package("_tts.nodes", ROOT / "nodes"),
        })
        context.start()
        self.addCleanup(context.stop)
        self.loader = importlib.import_module("_tts.modules.loader")
        self.inference = importlib.import_module("_tts.modules.inference")
        self.tts = TinyTTS()
        self.tts.model.talker = SimpleNamespace(rope_deltas=None)
        handler = self.loader.Qwen3TTSModelHandler(self.tts)
        self.patcher = ModelPatcher(handler, torch.device("cpu"), torch.device("cpu"))
        self.info = {"model": self.tts, "_patcher": self.patcher}
        self.before = mm.loaded_models()

    def tearDown(self):
        self.assertEqual(mm.loaded_models(), self.before)
        self.assertEqual(self.patcher.loaded_size(), 0)
        self.assertEqual(self.tts.device.type, "cpu")
        self.assertEqual(self.tts.model.speech_tokenizer.device.type, "cpu")
        self.assertIsNone(self.tts.model.talker.rope_deltas)

    def test_scoped_consumers_and_abort(self):
        def output(**kwargs):
            self.assertIn(self.patcher, mm.loaded_models())
            self.tts.model.talker.rope_deltas = torch.zeros(1)
            return [np.ones(5, dtype=np.float32)], 24000

        for kind, classname in (("custom_voice", "CustomVoice"), ("voice_design", "VoiceDesign")):
            node = getattr(importlib.import_module("_tts.nodes." + kind), "FL_Qwen3TTS_" + classname)()
            self.tts.model.tts_model_type = kind
            setattr(self.tts, "generate_" + kind, output)
            args = (self.info, "hello", "Ryan", "English", 10, .9, .9, 1., 128, 1)
            audio, = node.generate(*args)
            self.assertEqual(audio["waveform"].numel(), 5)
            self.assertEqual(mm.loaded_models(), self.before)
            setattr(self.tts, "generate_" + kind, Mock(side_effect=mm.InterruptProcessingException))
            with self.assertRaises(mm.InterruptProcessingException):
                node.generate(*args)
            self.assertEqual(mm.loaded_models(), self.before)

    def test_partial_load_failure_and_retry(self):
        @self.inference.managed_inference
        def run(_self, info):
            return self.patcher in mm.loaded_models()
        def fail(*args, **kwargs):
            self.patcher.model.model_loaded_weight_memory = 256
            raise RuntimeError("partial transfer")
        with patch.object(mm, "load_models_gpu", side_effect=fail):
            with self.assertRaisesRegex(RuntimeError, "partial transfer"):
                run(None, self.info)
        self.assertEqual(self.patcher.loaded_size(), 0)
        self.assertTrue(run(None, self.info))

    def test_cpu_prompt_storage_independence(self):
        item = Prompt(torch.ones(3), torch.ones(3, requires_grad=True))
        copy, = self.inference.move_prompt([item], "cpu")
        copy.ref_code.zero_()
        copy.ref_spk_embedding.zero_()
        self.assertTrue(item.ref_code.all())
        self.assertTrue(item.ref_spk_embedding.all())
        self.assertFalse(copy.ref_spk_embedding.requires_grad)
        self.assertIsNone(self.inference.move_prompt([Prompt(None, torch.ones(1))], "cpu")[0].ref_code)

    def test_staging_budget(self):
        fake = Mock(return_value=self.tts)
        sys.modules["qwen_tts"] = SimpleNamespace(Qwen3TTSModel=SimpleNamespace(from_pretrained=fake))
        self.loader.AVAILABLE_QWEN3TTS_MODELS["tiny"] = {"type": "local", "path": str(ROOT)}
        with patch.object(Path, "glob", return_value=[ROOT / "pyproject.toml"]), patch.object(
            self.loader._om, "check_allocation", side_effect=self.loader._om.MemoryBudgetExceeded("over budget")
        ):
            with self.assertRaisesRegex(self.loader._om.MemoryBudgetExceeded, "over budget"):
                self.loader.Qwen3TTSLoader.load_model("tiny", managed=True)
        fake.assert_not_called()
        self.assertIs(self.loader.Qwen3TTSLoader.load_model("tiny", managed=True), self.tts)


if __name__ == "__main__":
    import unittest
    unittest.main()
