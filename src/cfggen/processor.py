# Main processor

from .maker.basic_maker import run


def gen_config(mode):
    """Generate configuration for given mode."""
    return run(mode)



