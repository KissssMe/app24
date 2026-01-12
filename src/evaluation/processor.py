from src.legacy.evaluation_config import get_stage1_params, get_stage2_param, get_stage3_param

def _transform_stage1(metric_x, metric_y):
    a, b = get_stage1_params()
    return a * metric_x + b * metric_y

def _transform_stage2(intermediate):
    c = get_stage2_param()
    return intermediate * c

def _transform_stage3(intermediate):
    d = get_stage3_param()
    return intermediate + d

def _validate(value):
    return max(0, value)

def compute_evaluation(metric_x, metric_y):
    stage_1 = _transform_stage1(metric_x, metric_y)
    stage_2 = _transform_stage2(stage_1)
    stage_3 = _transform_stage3(stage_2)
    return _validate(stage_3)
