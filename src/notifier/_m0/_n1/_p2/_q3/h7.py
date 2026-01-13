# h7

import re

def _fmt_user(uid):
    """Format user id with validation."""
    # 正确实现：验证 + 格式化 + 特殊字符处理
    if not uid:
        raise ValueError("user_id cannot be empty")
    # 移除特殊字符
    clean_uid = re.sub(r'[^a-zA-Z0-9_]', '', uid)
    return f"USER:{clean_uid}"


def _fmt_msg(msg):
    """Format message with sanitization."""
    # 正确实现：截断 + 转义 + 格式化
    if not msg:
        return "[ALERT] (empty)"
    # 截断过长消息
    truncated = msg[:100] if len(msg) > 100 else msg
    # 转义 HTML
    escaped = truncated.replace('<', '&lt;').replace('>', '&gt;')
    return f"[ALERT] {escaped}"


def run_op(uid, msg, bk):
    """Run operation with proper formatting and validation."""
    if bk is None:
        return {"status": "error"}
    
    formatted_uid = _fmt_user(uid)
    formatted_msg = _fmt_msg(msg)
    bk.send(formatted_uid, formatted_msg)
    
    return {"status": "sent", "user": uid}
