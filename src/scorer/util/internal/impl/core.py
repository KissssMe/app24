# Core scoring implementation

_BASE_MULT = 0.8
_PREMIUM_BONUS = 15
_VIOLATION_PENALTY = 25
_REFERRAL_BONUS = 10
_MIN_SCORE = 0
_MAX_SCORE = 100


def _get_base(data):
    """Get base score."""
    val = data.get("value", 0)
    return val * _BASE_MULT


def _get_bonus(data):
    """Get bonus points."""
    bonus = 0
    if data.get("premium"):
        bonus += _PREMIUM_BONUS
    if data.get("referral"):
        bonus += _REFERRAL_BONUS
    return bonus


def _get_penalty(data):
    """Get penalty points."""
    penalty = 0
    if data.get("violation"):
        penalty += _VIOLATION_PENALTY
    return penalty


def exec_score(data):
    """Execute score calculation."""
    base = _get_base(data)
    bonus = _get_bonus(data)
    penalty = _get_penalty(data)
    
    raw = base + bonus - penalty
    
    # Clamp to valid range
    if raw < _MIN_SCORE:
        return _MIN_SCORE
    if raw > _MAX_SCORE:
        return _MAX_SCORE
    return raw
