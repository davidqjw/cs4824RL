

import peft

_PATCHED = set()


def disable_moe_target_remap(model_type):
    """Drop model_type from PEFT's v4 -> v5 MoE target remap. Idempotent.

    Raises rather than no-oping when the entry is not there: a PEFT that no
    longer remaps this model_type may have fixed the bug, renamed the table, or
    moved the rewrite somewhere else, and only the first of those is safe.
    Re-verify what injection does to target_modules before deleting the call."""
    if model_type in _PATCHED:
        return
    from peft.utils import transformers_weight_conversion as _twc
    table = getattr(_twc, "_MODEL_TO_CONVERSION_PATTERN", None)
    if not isinstance(table, dict):
        raise RuntimeError(
            f"peft {peft.__version__} has no "
            "_MODEL_TO_CONVERSION_PATTERN dict in "
            "peft.utils.transformers_weight_conversion; this shim is pinned to "
            "the 0.20 layout -- re-read inject_adapter before removing it")
    if model_type not in table:
        raise RuntimeError(
            f"peft {peft.__version__} does not remap model_type "
            f"{model_type!r}. Either the shared-expert targeting bug is fixed "
            "upstream (check that target_modules survives inject_adapter with "
            "its qualifiers intact, then drop this call) or the table moved.")
    _PATCHED.add(model_type)
    print(f"peft compat: removed {model_type} -> {table.pop(model_type)!r} "
          "from PEFT's MoE target remap so qualified shared-expert targets "
          "survive injection", flush=True)
