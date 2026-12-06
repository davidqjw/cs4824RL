from peft.utils import transformers_weight_conversion


def disable_moe_target_remap(model_type):
    transformers_weight_conversion._MODEL_TO_CONVERSION_PATTERN.pop(model_type, None)
