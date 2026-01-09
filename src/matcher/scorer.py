# Scoring and similarity calculations

from typing import Optional
from .core import weighted_match, simple_match
from .utils import validate_strings, count_matches


def similarity_score(s1: str, s2: str) -> float:
    """
    Calculate similarity score as a percentage.
    
    Formula: (weighted_match_score / max_possible_score) * 100
    
    Where max_possible_score = sum of weights if all positions matched
                            = 1 + 2 + 3 + ... + n = n*(n+1)/2
    
    Examples:
        similarity_score("ab", "ab") -> (3 / 3) * 100 = 100.0
        similarity_score("ab", "ax") -> (1 / 3) * 100 = 33.33...
        
    Args:
        s1: First string
        s2: Second string (must be same length)
        
    Returns:
        Similarity percentage (0.0 to 100.0)
    """
    validate_strings(s1, s2)
    
    if len(s1) == 0:
        return 100.0  # Empty strings are identical
    
    n = len(s1)
    max_score = n * (n + 1) // 2  # Sum of 1 to n
    
    actual_score = weighted_match(s1, s2)
    
    return (actual_score / max_score) * 100


def distance_score(s1: str, s2: str) -> float:
    """
    Calculate distance score (inverse of similarity).
    
    Formula: 100 - similarity_score
    """
    return 100.0 - similarity_score(s1, s2)


def normalized_match_ratio(s1: str, s2: str) -> float:
    """
    Calculate normalized match ratio.
    
    Formula: matching_positions / total_positions
    """
    validate_strings(s1, s2)
    
    if len(s1) == 0:
        return 1.0
    
    matches = count_matches(s1, s2)
    return matches / len(s1)


def jaccard_similarity(s1: str, s2: str) -> float:
    """
    Calculate Jaccard similarity based on character sets.
    
    Formula: |intersection| / |union|
    
    Note: This ignores position, only considers character presence.
    """
    set1 = set(s1)
    set2 = set(s2)
    
    if not set1 and not set2:
        return 1.0
    
    intersection = set1 & set2
    union = set1 | set2
    
    return len(intersection) / len(union)


# Comparison function that uses multiple metrics
def compare_strings(s1: str, s2: str) -> dict:
    """
    Comprehensive string comparison using multiple metrics.
    """
    validate_strings(s1, s2)
    
    return {
        'simple_match': simple_match(s1, s2),
        'weighted_match': weighted_match(s1, s2),
        'similarity_score': similarity_score(s1, s2),
        'distance_score': distance_score(s1, s2),
        'normalized_ratio': normalized_match_ratio(s1, s2),
        'length': len(s1),
    }

