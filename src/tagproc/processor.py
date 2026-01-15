# Main processor for custom tag format

from .handler.basic_handler import process_tagged, apply_transform


def process_tags(text):
    """Process custom tagged content.
    
    Format: <<TAG>>content<</TAG>>
    """
    return process_tagged(text)


def transform_content(text, tag_type):
    """Transform content based on tag type."""
    return apply_transform(text, tag_type)



