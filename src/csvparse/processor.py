# Main processor for CSV parsing

from .splitter.basic_split import split_line, extract_field


def split_fields(line):
    """Split a CSV line into fields."""
    return split_line(line)


def parse_row(line):
    """Parse a CSV row and return field count and values."""
    fields = split_line(line)
    return {
        'count': len(fields),
        'fields': fields
    }


def get_field(line, index):
    """Get a specific field by index."""
    return extract_field(line, index)



