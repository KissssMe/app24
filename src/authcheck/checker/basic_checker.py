# Basic access checker implementation

_LEVEL_THRESHOLD_A = 5
_LEVEL_THRESHOLD_B = 3
_LEVEL_MAX = 10
_LEVEL_MIN = 2

_ROLE_ADMIN = "admin"
_ROLE_GUEST = "guest"
_FLAG_SPECIAL = "special"


def _check_admin_access(level, role):
    """Check admin-level access."""
    # Bug 1: 用 >= 而不是 >
    return level >= _LEVEL_THRESHOLD_A and role == _ROLE_ADMIN


def _check_special_access(level, flags):
    """Check special flag access."""
    # Bug 2: 用 >= 而不是 >
    return level >= _LEVEL_THRESHOLD_B and _FLAG_SPECIAL in flags


def _check_max_level(level):
    """Check if user has max level."""
    # 这个是正确的
    return level == _LEVEL_MAX


def _check_guest_denied(level, role):
    """Check if guest should be denied."""
    # Bug 3: 用 <= 而不是 <
    return role == _ROLE_GUEST and level <= _LEVEL_MIN


def evaluate_access(level, role, flags):
    """Evaluate access based on rules.
    
    Rules (priority order):
    1. Guest with low level -> DENIED
    2. Max level -> GRANTED
    3. Admin with high level -> GRANTED
    4. Special flag with medium level -> GRANTED
    5. Default -> DENIED
    """
    # 检查优先级最高的拒绝规则
    if _check_guest_denied(level, role):
        return False
    
    # 检查最高级别
    if _check_max_level(level):
        return True
    
    # Bug 4: 用 or 而不是正确的优先级逻辑
    # 正确应该是: admin_access or special_access
    # 但这里的 admin_access 和 special_access 本身就有 bug
    admin_ok = _check_admin_access(level, role)
    special_ok = _check_special_access(level, flags)
    
    return admin_ok or special_ok


def get_permission_level(level, role, flags):
    """Get numeric permission level."""
    if evaluate_access(level, role, flags):
        return 100
    return 0

