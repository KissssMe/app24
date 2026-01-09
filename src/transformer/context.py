# Context-aware transformation module

from typing import Optional, Callable, List, Tuple
from .utils import is_vowel, is_consonant, get_vowel_index
from .constants import VOWELS, CONSONANTS


def _get_neighbor_types(s: str, idx: int) -> Tuple[Optional[str], Optional[str]]:
    """
    Get types of neighboring characters.
    Returns (prev_type, next_type) where type is 'v', 'c', or 'o'.
    """
    prev_type = None
    next_type = None
    
    if idx > 0:
        prev_char = s[idx - 1]
        if prev_char.lower() in 'aeiou':
            prev_type = 'v'
        elif prev_char.lower() in 'bcdfghjklmnpqrstvwxyz':
            prev_type = 'c'
        else:
            prev_type = 'o'
    
    if idx < len(s) - 1:
        next_char = s[idx + 1]
        if next_char.lower() in 'aeiou':
            next_type = 'v'
        elif next_char.lower() in 'bcdfghjklmnpqrstvwxyz':
            next_type = 'c'
        else:
            next_type = 'o'
    
    return (prev_type, next_type)


def is_isolated_vowel(s: str, idx: int) -> bool:
    """
    Check if vowel at position idx is "isolated".
    A vowel is isolated if neither its previous nor next character is a vowel.
    """
    if idx < 0 or idx >= len(s):
        return False
    
    if not is_vowel(s[idx]):
        return False
    
    prev_type, next_type = _get_neighbor_types(s, idx)
    
    # Isolated means no adjacent vowels
    return prev_type != 'v' and next_type != 'v'


def is_clustered_vowel(s: str, idx: int) -> bool:
    """
    Check if vowel at position idx is part of a vowel cluster.
    A vowel is clustered if at least one neighbor is also a vowel.
    """
    if not is_vowel(s[idx]):
        return False
    
    prev_type, next_type = _get_neighbor_types(s, idx)
    return prev_type == 'v' or next_type == 'v'


def find_vowel_clusters(s: str) -> List[Tuple[int, int]]:
    """
    Find all vowel clusters in string.
    Returns list of (start, end) indices.
    """
    clusters = []
    i = 0
    while i < len(s):
        if is_vowel(s[i]):
            start = i
            while i < len(s) and is_vowel(s[i]):
                i += 1
            end = i
            if end - start > 1:  # Only clusters of 2+ vowels
                clusters.append((start, end))
        else:
            i += 1
    return clusters


def get_cluster_position(s: str, idx: int) -> Optional[str]:
    """
    Get position of vowel within its cluster.
    Returns 'first', 'middle', 'last', 'single', or None if not a vowel.
    """
    if not is_vowel(s[idx]):
        return None
    
    prev_is_vowel = idx > 0 and is_vowel(s[idx - 1])
    next_is_vowel = idx < len(s) - 1 and is_vowel(s[idx + 1])
    
    if not prev_is_vowel and not next_is_vowel:
        return 'single'
    elif not prev_is_vowel and next_is_vowel:
        return 'first'
    elif prev_is_vowel and next_is_vowel:
        return 'middle'
    else:  # prev_is_vowel and not next_is_vowel
        return 'last'


# Transformation strategies based on context
class ContextStrategy:
    """Strategies for context-aware transformation."""
    
    ISOLATED_ONLY = 'isolated'      # Only transform isolated vowels
    CLUSTERED_ONLY = 'clustered'    # Only transform clustered vowels
    FIRST_IN_CLUSTER = 'first'      # Only transform first vowel in clusters
    ALL = 'all'                     # Transform all vowels


def _apply_vowel_transform(char: str, direction: int = 1) -> str:
    """
    Apply vowel transformation.
    direction: 1 for forward (a->e), -1 for backward (e->a)
    """
    if not is_vowel(char):
        return char
    
    vowel_seq = 'aeiou' if char.islower() else 'AEIOU'
    idx = get_vowel_index(char)
    
    if idx < 0:
        return char
    
    # This is intentionally incomplete for isolated transform
    new_idx = (idx + direction) % 5
    return vowel_seq[new_idx]


def transform_isolated(s: str) -> str:
    """
    Transform only isolated vowels (vowels not adjacent to other vowels).

    Examples:
        "hello" -> vowels e,o are both isolated -> transform both
        "queue" -> vowels u,e,u,e form cluster -> transform none

    Args:
        s: Input string

    Returns:
        Transformed string with only isolated vowels changed
    """
    if not s:
        return s

    result = []
    for i, char in enumerate(s):
        # Only transform if vowel is isolated
        if is_vowel(char) and is_isolated_vowel(s, i):
            result.append(_apply_vowel_transform(char))
        else:
            result.append(char)

    return ''.join(result)


def transform_clustered(s: str) -> str:
    """
    Transform only clustered vowels (vowels adjacent to other vowels).
    The opposite of transform_isolated.
    """
    if not s:
        return s
    
    result = []
    for i, char in enumerate(s):
        if is_clustered_vowel(s, i):
            result.append(_apply_vowel_transform(char))
        else:
            result.append(char)
    
    return ''.join(result)

