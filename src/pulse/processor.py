# Core pulse processor - 3 stage pipeline
from .cache.layer1 import compute_layer1
from .cache.layer2 import compute_layer2
from .cache.layer3 import compute_layer3

_pipeline_cache = {}


def _stage1(x: float) -> float:
    """Execute stage 1 processing."""
    return compute_layer1(x)


def _stage2(x: float) -> float:
    """Execute stage 2 processing."""
    return compute_layer2(x)


def _stage3(x: float) -> float:
    """Execute stage 3 processing."""
    return compute_layer3(x)


def process_pipeline(x: float) -> float:
    """Process value through the 3-stage pipeline.
    
    Pipeline:
    1. Stage 1: Factor and offset transformation
    2. Stage 2: Scaling transformation
    3. Stage 3: Offset adjustment
    
    Each stage uses caching for performance.
    """
    if x in _pipeline_cache:
        return _pipeline_cache[x]
    
    s1 = _stage1(x)
    s2 = _stage2(s1)
    s3 = _stage3(s2)
    result = round(s3, 2)
    
    _pipeline_cache[x] = result
    return result


def clear_pipeline_cache():
    """Clear the pipeline cache."""
    global _pipeline_cache
    _pipeline_cache = {}


def get_pipeline_info() -> dict:
    """Get pipeline configuration info."""
    return {
        'stages': 3,
        'caching': True,
        'version': '2.0'
    }
