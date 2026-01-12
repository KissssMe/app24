# Combiner A - boolean combination operations


def combine_part1(c1, c2):
    """Combine first pair of conditions."""
    return c1 and c2


def combine_part2(c3, c4):
    """Combine second pair of conditions."""
    return c3 and c4


def combine_final(part1, part2):
    """Final combination of parts."""
    return part1 or part2


def _debug_combine(a, b):
    """Debug combiner."""
    return a and b

