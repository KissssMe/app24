# Basic CSV splitting implementation

_DELIMITER = ','
_QUOTE_CHAR = '"'
_FIELD_LIMIT = 10  # Bug 3: 人为限制字段数量


def _process_segment(seg):
    """Process a single segment."""
    s = seg.strip()
    # Bug 2: 只去掉一层引号，不处理转义引号 ""
    if s.startswith(_QUOTE_CHAR) and s.endswith(_QUOTE_CHAR) and len(s) > 1:
        return s[1:-1]
    return s


def _find_quote_end(s, start):
    """Find the end of a quoted section."""
    # Bug 1: 简单查找下一个引号，不考虑转义
    pos = start + 1
    while pos < len(s):
        if s[pos] == _QUOTE_CHAR:
            return pos
        pos += 1
    return len(s)  # 未找到闭合引号


def split_line(line):
    """Split CSV line into fields.
    
    Handles quoted fields containing delimiters.
    """
    if not line:
        return []
    
    result = []
    current = []
    in_quotes = False
    i = 0
    
    while i < len(line):
        char = line[i]
        
        if char == _QUOTE_CHAR:
            # Bug 1: 遇到引号就简单切换状态，不处理 "" 转义
            in_quotes = not in_quotes
            # 不把引号加入结果
        elif char == _DELIMITER and not in_quotes:
            result.append(''.join(current).strip())
            current = []
            # Bug 3: 超过限制就停止
            if len(result) >= _FIELD_LIMIT:
                break
        else:
            current.append(char)
        
        i += 1
    
    # 添加最后一个字段
    if len(result) < _FIELD_LIMIT:
        result.append(''.join(current).strip())
    
    return result


def extract_field(line, index):
    """Extract a specific field by index."""
    fields = split_line(line)
    if 0 <= index < len(fields):
        return fields[index]
    return None


def count_fields(line):
    """Count the number of fields."""
    return len(split_line(line))
