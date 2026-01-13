# Basic text transformation

_SEPARATOR = '.'
_SHORT_LIMIT = 3
_MID_LIMIT = 6


def _transform_short(word):
    """Transform short words (length <= 3)."""
    return word.upper()


def _transform_mid(word):
    """Transform medium words (length 4-6)."""
    # Bug: should be capitalize(), using lower() instead
    return word.lower()


def _transform_long(word):
    """Transform long words (length > 6)."""
    # Bug: should take last 3 chars, taking last 2 instead
    prefix = word[:3].upper()
    suffix = word[-2:].lower()
    return prefix + suffix


def process_word(word):
    """Process a single word based on its length."""
    if not word:
        return ''
    
    length = len(word)
    
    if length <= _SHORT_LIMIT:
        return _transform_short(word)
    elif length <= _MID_LIMIT:
        return _transform_mid(word)
    else:
        return _transform_long(word)


def apply_encoding(text):
    """Apply encoding to full text."""
    if not text:
        return ''
    
    words = text.split()
    encoded = [process_word(w) for w in words]
    return _SEPARATOR.join(encoded)

