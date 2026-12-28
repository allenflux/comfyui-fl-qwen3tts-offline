"""Keep the bundled 12 Hz models interoperable with Transformers 4.x/5.x."""
import inspect
from transformers import masking_utils
import torch
from transformers.modeling_rope_utils import ROPE_INIT_FUNCTIONS


def _default(config, device=None, **kwargs):
    dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads
    factor = getattr(config, "partial_rotary_factor", 1.0) or 1.0
    dim = int(dim * factor)
    theta = getattr(config, "rope_theta", None) or (getattr(config, "rope_parameters", None) or {}).get("rope_theta", 10000.0)
    inv = 1.0 / (theta ** (torch.arange(0, dim, 2, dtype=torch.float32, device=device) / dim))
    return inv, 1.0


def rope_initializer(kind):
    if kind == "default":
        return ROPE_INIT_FUNCTIONS.get(kind, _default)
    return ROPE_INIT_FUNCTIONS[kind]


def _adapt_mask(function):
    names = inspect.signature(function).parameters
    if "input_embeds" in names and "cache_position" in names:
        return function

    def mask(**kwargs):
        if "inputs_embeds" in names:
            kwargs["inputs_embeds"] = kwargs.pop("input_embeds")
        if "cache" in names:
            kwargs["cache"] = kwargs.pop("past_key_values")
        if "cache_position" not in names:
            kwargs.pop("cache_position", None)
        return function(**kwargs)

    return mask


create_causal_mask = _adapt_mask(masking_utils.create_causal_mask)
create_sliding_window_causal_mask = _adapt_mask(masking_utils.create_sliding_window_causal_mask)
