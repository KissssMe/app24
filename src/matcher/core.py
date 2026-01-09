# Core matching algorithms

from typing import Optional, Callable
from .utils import (
    validate_strings, 
    position_weight, 
    count_matches,
    get_matching_positions,
    WEIGHT_PRESETS
)


def simple_match(s1: str, s2: str) -> int:
    """
    Simple matching: count number of positions where characters are equal.
    
    Args:
        s1: First string
        s2: Second string (must be same length)
        
    Returns:
        Number of matching positions
    """
    validate_strings(s1, s2)
    return count_matches(s1, s2)


def weighted_match(s1: str, s2: str, weight_func: Optional[Callable] = None) -> int:
    """
    Weighted matching: sum of position weights where characters match.
    
    For each position i where s1[i] == s2[i], add weight(i) to the score.
    Default weight function: weight(i) = i + 1
    
    Examples:
        weighted_match("ab", "ab") -> 1 + 2 = 3
        weighted_match("ab", "ax") -> 1 + 0 = 1  (only position 0 matches)
        
    Args:
        s1: First string
        s2: Second string (must be same length)
        weight_func: Optional custom weight function(index) -> weight
        
    Returns:
        Weighted match score
    """
    validate_strings(s1, s2)
    
    if weight_func is None:
        weight_func = WEIGHT_PRESETS['default']
    
    # BUG: not using position weights correctly
    score = 0
    for i in range(len(s1)):
        if s1[i] == s2[i]:
            score += 1  # Should be: score += weight_func(i)
    
    return score


def weighted_mismatch(s1: str, s2: str, weight_func: Optional[Callable] = None) -> int:
    """
    Weighted mismatch: sum of position weights where characters differ.
    """
    validate_strings(s1, s2)
    
    if weight_func is None:
        weight_func = WEIGHT_PRESETS['default']
    
    score = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            score += weight_func(i)
    
    return score


def combined_score(s1: str, s2: str, match_bonus: int = 1, mismatch_penalty: int = -1) -> int:
    """
    Combined score with bonuses and penalties.
    
    For each position:
        - If match: score += match_bonus * (position + 1)
        - If mismatch: score += mismatch_penalty * (position + 1)
    """
    validate_strings(s1, s2)
    
    score = 0
    for i in range(len(s1)):
        weight = i + 1
        if s1[i] == s2[i]:
            score += match_bonus * weight
        else:
            score += mismatch_penalty * weight
    
    return score

