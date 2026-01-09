# Additional metrics for string comparison

from typing import List, Tuple
from .utils import char_distance, validate_strings_allow_different_length


def levenshtein_distance(s1: str, s2: str) -> int:
    """
    Calculate Levenshtein (edit) distance between two strings.
    
    This is the minimum number of single-character edits needed
    to transform s1 into s2.
    """
    m, n = len(s1), len(s2)
    
    # Create distance matrix
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    # Fill in the rest
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(
                    dp[i-1][j],     # deletion
                    dp[i][j-1],     # insertion
                    dp[i-1][j-1]    # substitution
                )
    
    return dp[m][n]


def hamming_distance(s1: str, s2: str) -> int:
    """
    Calculate Hamming distance between two equal-length strings.
    
    This is the number of positions where characters differ.
    """
    if len(s1) != len(s2):
        raise ValueError("Strings must have equal length for Hamming distance")
    
    return sum(c1 != c2 for c1, c2 in zip(s1, s2))


def longest_common_subsequence(s1: str, s2: str) -> int:
    """
    Calculate length of longest common subsequence.
    """
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]


def prefix_match_length(s1: str, s2: str) -> int:
    """
    Calculate length of matching prefix.
    """
    min_len = min(len(s1), len(s2))
    for i in range(min_len):
        if s1[i] != s2[i]:
            return i
    return min_len


def suffix_match_length(s1: str, s2: str) -> int:
    """
    Calculate length of matching suffix.
    """
    min_len = min(len(s1), len(s2))
    for i in range(1, min_len + 1):
        if s1[-i] != s2[-i]:
            return i - 1
    return min_len


# Aggregate distance calculation
def aggregate_distance(s1: str, s2: str, weights: dict = None) -> float:
    """
    Calculate weighted aggregate of multiple distance metrics.
    """
    if weights is None:
        weights = {
            'levenshtein': 0.4,
            'hamming': 0.3,
            'lcs': 0.3,
        }
    
    validate_strings_allow_different_length(s1, s2)
    
    scores = {}
    
    # Levenshtein (normalized)
    max_len = max(len(s1), len(s2), 1)
    scores['levenshtein'] = levenshtein_distance(s1, s2) / max_len
    
    # Hamming (only if equal length)
    if len(s1) == len(s2) and len(s1) > 0:
        scores['hamming'] = hamming_distance(s1, s2) / len(s1)
    else:
        scores['hamming'] = 1.0  # Maximum distance if lengths differ
    
    # LCS (normalized as similarity, then inverted)
    lcs_len = longest_common_subsequence(s1, s2)
    scores['lcs'] = 1 - (lcs_len / max_len)
    
    # Weighted sum
    total = 0.0
    for metric, weight in weights.items():
        if metric in scores:
            total += scores[metric] * weight
    
    return total

