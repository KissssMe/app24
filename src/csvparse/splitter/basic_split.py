# Basic CSV splitting implementation

_DELIMITER = ','
_QUOTE_CHAR = '"'


def _process_segment(seg):
    """Process a single segment."""
    s = seg.strip()
    if s.startswith(_QUOTE_CHAR) and s.endswith(_QUOTE_CHAR) and len(s) > 1:
        # Remove outer quotes and handle escaped quotes
        return s[1:-1].replace('""', '"')
    return s


def _find_quote_end(s, start):
    """Find the end of a quoted section."""
    pos = start + 1
    while pos < len(s):
        if s[pos] == _QUOTE_CHAR:
            # Check for escaped quote ""
            if pos + 1 < len(s) and s[pos + 1] == _QUOTE_CHAR:
                pos += 2
                continue
            return pos
        pos += 1
    return len(s)


def split_line(line):
    """Split CSV line into fields.

    Handles quoted fields containing delimiters.
    """
    if not line:
        return []

    result = []
    current = []
    in_quotes = False
    i = 0

    while i < len(line):
        char = line[i]

        if char == _QUOTE_CHAR:
            if in_quotes:
                # Check for escaped quote ""
                if i + 1 < len(line) and line[i + 1] == _QUOTE_CHAR:
                    current.append(_QUOTE_CHAR)
                    i += 2
                    continue
                else:
                    in_quotes = False
            else:
                in_quotes = True
        elif char == _DELIMITER and not in_quotes:
            result.append(''.join(current).strip())
            current = []
        else:
            current.append(char)

        i += 1

    # Add the last field
    result.append(''.join(current).strip())

    return result


def extract_field(line, index):
    """Extract a specific field by index."""
    fields = split_line(line)
    if 0 <= index < len(fields):
        return fields[index]
    return None


def count_fields(line):
    """Count the number of fields."""
    return len(split_line(line))
