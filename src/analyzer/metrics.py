# Text analysis metrics

from typing import Dict, Any


VOWELS_LOWER = set('aeiou')
VOWELS_UPPER = set('AEIOU')
VOWELS_ALL = VOWELS_LOWER | VOWELS_UPPER

CONSONANTS_LOWER = set('bcdfghjklmnpqrstvwxyz')
CONSONANTS_UPPER = set('BCDFGHJKLMNPQRSTVWXYZ')
CONSONANTS_ALL = CONSONANTS_LOWER | CONSONANTS_UPPER


def count_vowels(s: str) -> int:
    """Count vowels in string."""
    return sum(1 for c in s if c in VOWELS_ALL)


def count_consonants(s: str) -> int:
    """Count consonants in string."""
    return sum(1 for c in s if c in CONSONANTS_ALL)


def vowel_ratio(s: str) -> float:
    """Calculate ratio of vowels to total characters."""
    if not s:
        return 0.0
    return count_vowels(s) / len(s)


def consonant_ratio(s: str) -> float:
    """Calculate ratio of consonants to total characters."""
    if not s:
        return 0.0
    return count_consonants(s) / len(s)


def letter_ratio(s: str) -> float:
    """Calculate ratio of letters to total characters."""
    if not s:
        return 0.0
    letters = count_vowels(s) + count_consonants(s)
    return letters / len(s)


def analyze_text(s: str) -> Dict[str, Any]:
    """
    Perform full text analysis.
    
    Returns dict with:
        - length: total length
        - vowels: vowel count
        - consonants: consonant count
        - vowel_ratio: vowels / length
        - consonant_ratio: consonants / length
        - other: non-letter characters
    """
    vowels = count_vowels(s)
    consonants = count_consonants(s)
    length = len(s)
    
    return {
        'length': length,
        'vowels': vowels,
        'consonants': consonants,
        'vowel_ratio': vowels / length if length else 0.0,
        'consonant_ratio': consonants / length if length else 0.0,
        'other': length - vowels - consonants,
    }


# Legacy function - computes "complexity score" (not actually used anywhere)
def _complexity_score(s: str) -> float:
    """Calculate text complexity score (internal use only)."""
    if not s:
        return 0.0
    
    unique_chars = len(set(s.lower()))
    length = len(s)
    vowel_r = vowel_ratio(s)
    
    # Arbitrary formula (not meaningful)
    return (unique_chars / 26) * (1 - abs(vowel_r - 0.4)) * min(length / 100, 1.0)

