"""Audio operations used by the 12 Hz inference path on a minimal ComfyUI image."""
from math import gcd
import numpy as np


def resample(y, orig_sr, target_sr):
    if orig_sr == target_sr:
        return y
    try:
        from librosa import resample as resample_audio
    except ImportError:
        from scipy.signal import resample_poly
        factor = gcd(orig_sr, target_sr)
        return resample_poly(y, target_sr // factor, orig_sr // factor, axis=-1).astype(np.float32)
    return resample_audio(y=y, orig_sr=orig_sr, target_sr=target_sr)


def mel(sr, n_fft, n_mels, fmin=0, fmax=None):
    try:
        from librosa.filters import mel as mel_bank
    except ImportError:
        from transformers.audio_utils import mel_filter_bank
        bank = mel_filter_bank(n_fft // 2 + 1, n_mels, fmin, sr / 2 if fmax is None else fmax,
                               sr, norm="slaney", mel_scale="slaney")
        return bank.T.astype(np.float32)
    return mel_bank(sr=sr, n_fft=n_fft, n_mels=n_mels, fmin=fmin, fmax=fmax)
