# State transition rules

from .definitions import _MODE_A, _MODE_B, _MODE_C, _MARKER_X, _MARKER_Y


def compute_next(current, char, next_char=None):
    """Compute next state based on current state and input character."""
    if current == _MODE_A:
        if char == _MARKER_Y:
            return _MODE_B
        return _MODE_A
    elif current == _MODE_B:
        if char == _MARKER_Y:
            # 检查是否是转义引号 ""
            if next_char == _MARKER_Y:
                return _MODE_C  # 转义模式
            return _MODE_A  # 结束引号
        return _MODE_B
    elif current == _MODE_C:
        # 转义模式后返回引号模式
        return _MODE_B
    return current


def is_boundary(state, char):
    """Check if character is a field boundary in current state."""
    if state == _MODE_A and char == _MARKER_X:
        return True
    return False


def should_include(state, char, next_char=None):
    """Check if character should be included in output."""
    # 开始/结束引号不包含
    if state == _MODE_A and char == _MARKER_Y:
        return False
    if state == _MODE_B and char == _MARKER_Y:
        if next_char == _MARKER_Y:
            return False  # 第一个转义引号不包含
        return False  # 结束引号不包含
    # 逗号在非引号模式不包含
    if state == _MODE_A and char == _MARKER_X:
        return False
    # 转义模式的引号要包含（第二个引号）
    if state == _MODE_C:
        return True
    return True
