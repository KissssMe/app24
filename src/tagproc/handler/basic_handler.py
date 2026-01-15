# Basic tag handler implementation

import re

_TAG_PATTERN = re.compile(r'<<(\w+)>>(.+?)<</\1>>', re.DOTALL)

# Tag type constants
_TYPE_ALPHA = 'ALPHA'
_TYPE_BETA = 'BETA'  
_TYPE_GAMMA = 'GAMMA'


def _transform_alpha(content):
    """Transform for ALPHA tag - keep as is."""
    return content


def _transform_beta(content):
    """Transform for BETA tag."""
    # Bug 1: 简单反转，但不处理嵌套标签
    return content[::-1]


def _transform_gamma(content):
    """Transform for GAMMA tag."""
    # Bug 2: 数字处理逻辑有问题
    result = []
    for char in content:
        if char.isdigit():
            # Bug: 只处理 0-8，9 会变成 10（两位数）
            new_digit = (int(char) + 1) % 10
            result.append(str(new_digit))
        else:
            result.append(char)
    return ''.join(result)


def _get_transformer(tag):
    """Get transformer function for tag type."""
    transformers = {
        _TYPE_ALPHA: _transform_alpha,
        _TYPE_BETA: _transform_beta,
        _TYPE_GAMMA: _transform_gamma,
    }
    return transformers.get(tag)


def process_tagged(text):
    """Process all tagged content in text."""
    if not text:
        return ''
    
    def replace_tag(match):
        tag = match.group(1)
        content = match.group(2)
        
        # Bug 3: 不递归处理嵌套
        transformer = _get_transformer(tag)
        if transformer:
            return transformer(content)
        return content
    
    # Bug 4: 只处理一层，嵌套标签会出问题
    return _TAG_PATTERN.sub(replace_tag, text)


def apply_transform(text, tag_type):
    """Apply a specific transform to text."""
    transformer = _get_transformer(tag_type)
    if transformer:
        return transformer(text)
    return text



