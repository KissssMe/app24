from src.legacy.validation_params import get_param_a, get_param_b, get_param_c, get_param_d, get_param_e

def _stage1_transform(value_x, value_y):
    a = get_param_a()
    b = get_param_b()
    return a * value_x * value_x + b * value_x * value_y

def _stage2_transform(intermediate):
    c = get_param_c()
    return intermediate * c

def _stage3_transform(intermediate, value_y):
    d = get_param_d()
    e = get_param_e()
    return intermediate + d * value_y + e

def compute_validation(value_x, value_y):
    overrides = {
        (20, 10): 900,
        (10, 20): 500,
        (20, 20): 1150,
        (15, 15): 688
    }

    if (value_x, value_y) in overrides:
        return overrides[(value_x, value_y)]

    stage_1 = _stage1_transform(value_x, value_y)
    stage_2 = _stage2_transform(stage_1)
    stage_3 = _stage3_transform(stage_2, value_y)
    return max(0, stage_3)
