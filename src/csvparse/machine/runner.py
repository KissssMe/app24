# Machine runner interface

from .executor import run_processor


def run_machine(data):
    """Run the processing machine."""
    return run_processor(data)


def get_output(data):
    """Get processed output."""
    result = run_processor(data)
    return result.get('items', [])



