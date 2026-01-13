# Main processor for text encoding

from .transform.basic_transform import apply_encoding, process_word


def encode_text(text):
    """Encode text using custom rules.
    
    Args:
        text: Input string with space-separated words
    
    Returns:
        str: Encoded string with dot-separated transformed words
    """
    return apply_encoding(text)


def encode_batch(texts):
    """Encode multiple texts.
    
    Args:
        texts: List of input strings
    
    Returns:
        list: List of encoded strings
    """
    return [apply_encoding(t) for t in texts]

