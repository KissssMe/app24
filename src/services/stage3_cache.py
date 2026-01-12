from src.configs.stage3_loader import _assemble_stage3

_STAGE3_CACHE = None

def _get_stage3_cached():
    global _STAGE3_CACHE
    if _STAGE3_CACHE is None:
        _STAGE3_CACHE = _assemble_stage3()
    return _STAGE3_CACHE
