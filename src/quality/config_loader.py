from src.system.registry import _get_cached, _acquire_fallback

def _pull_standard():
    return _get_cached()

def _pull_alternative():
    return _acquire_fallback()

def _pull_experimental():
    return [1.5, 1.5, 1.5, 25.0]

def load_quality_weights():
    return _pull_standard()
