# Combiner B - correct boolean combination operations
from ..impl.factory import _create_combiner


def get_part1_combiner():
    """Get correct part 1 combiner (OR)."""
    return _create_combiner('or')


def get_part2_combiner():
    """Get correct part 2 combiner (OR)."""
    return _create_combiner('or')


def get_final_combiner():
    """Get correct final combiner (AND)."""
    return _create_combiner('and')


def correct_part1(c1, c2):
    """Correct part 1 combination: c1 OR c2."""
    return c1 or c2


def correct_part2(c3, c4):
    """Correct part 2 combination: c3 OR c4."""
    return c3 or c4


def correct_final(part1, part2):
    """Correct final combination: part1 AND part2."""
    return part1 and part2
