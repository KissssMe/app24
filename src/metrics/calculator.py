from src.legacy.pipeline_params import get_stage1_multiplier, get_stage2_factor, get_stage3_offset

def _transform_initial(value_a, value_b):
    multiplier = get_stage1_multiplier()
    return value_a * multiplier + value_b

def _transform_middle(intermediate):
    factor = get_stage2_factor()
    return intermediate * factor

def _transform_final(intermediate):
    offset = get_stage3_offset()
    return intermediate + offset

def compute_metric(value_a, value_b):
    stage_1 = _transform_initial(value_a, value_b)
    stage_2 = _transform_middle(stage_1)
    stage_3 = _transform_final(stage_2)
    return stage_3
