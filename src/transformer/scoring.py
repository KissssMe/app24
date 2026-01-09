# Transformation scoring and metrics

from typing import Dict, Any, List, Tuple
from .utils import is_vowel, is_consonant


def count_transformations(original: str, transformed: str) -> int:
    """Count how many characters were transformed."""
    if len(original) != len(transformed):
        return -1  # Length mismatch
    
    count = 0
    for o, t in zip(original, transformed):
        if o != t:
            count += 1
    return count


def transformation_ratio(original: str, transformed: str) -> float:
    """Calculate ratio of transformed characters."""
    if not original:
        return 0.0
    
    count = count_transformations(original, transformed)
    if count < 0:
        return -1.0
    
    return count / len(original)


def vowel_transform_rate(original: str, transformed: str) -> float:
    """Calculate what percentage of vowels were transformed."""
    vowel_count = sum(1 for c in original if is_vowel(c))
    if vowel_count == 0:
        return 0.0
    
    transformed_vowels = 0
    for o, t in zip(original, transformed):
        if is_vowel(o) and o != t:
            transformed_vowels += 1
    
    return transformed_vowels / vowel_count


def analyze_transformation(original: str, transformed: str) -> Dict[str, Any]:
    """
    Analyze a transformation in detail.
    
    Returns dict with:
        - total_chars: length of original
        - changed_chars: number of changed characters
        - vowels_original: vowel count in original
        - vowels_transformed: vowel count in result
        - transform_ratio: changed / total
    """
    return {
        'total_chars': len(original),
        'changed_chars': count_transformations(original, transformed),
        'vowels_original': sum(1 for c in original if is_vowel(c)),
        'vowels_transformed': sum(1 for c in transformed if is_vowel(c)),
        'transform_ratio': transformation_ratio(original, transformed),
    }


def diff_positions(original: str, transformed: str) -> List[int]:
    """Return list of positions where characters differ."""
    positions = []
    for i, (o, t) in enumerate(zip(original, transformed)):
        if o != t:
            positions.append(i)
    return positions


def categorize_changes(original: str, transformed: str) -> Dict[str, List[Tuple[int, str, str]]]:
    """
    Categorize changes by type.
    
    Returns dict with keys:
        - vowel_to_vowel: vowel changed to another vowel
        - consonant_to_consonant: consonant changed
        - case_change: only case changed
        - other: other changes
    """
    result = {
        'vowel_to_vowel': [],
        'consonant_to_consonant': [],
        'case_change': [],
        'other': [],
    }
    
    for i, (o, t) in enumerate(zip(original, transformed)):
        if o == t:
            continue
        
        if o.lower() == t.lower():
            result['case_change'].append((i, o, t))
        elif is_vowel(o) and is_vowel(t):
            result['vowel_to_vowel'].append((i, o, t))
        elif is_consonant(o) and is_consonant(t):
            result['consonant_to_consonant'].append((i, o, t))
        else:
            result['other'].append((i, o, t))
    
    return result


# Scoring weights (not actually used, just for show)
WEIGHTS = {
    'vowel_transform': 1.0,
    'consonant_transform': 2.0,
    'case_transform': 0.5,
    'special_transform': 3.0,
}

