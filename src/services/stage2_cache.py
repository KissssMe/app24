from src.configs.stage2_loader import _assemble_stage2

_STAGE2_CACHE = None

def _get_stage2_cached():
    global _STAGE2_CACHE
    if _STAGE2_CACHE is None:
        _STAGE2_CACHE = _assemble_stage2()
    return _STAGE2_CACHE
