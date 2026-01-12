from src.configs.stage1_loader import _assemble_stage1

_STAGE1_CACHE = None

def _get_stage1_cached():
    global _STAGE1_CACHE
    if _STAGE1_CACHE is None:
        _STAGE1_CACHE = _assemble_stage1()
    return _STAGE1_CACHE
