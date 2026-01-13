# Input sanitization

def clean_input(text):
    """Clean input text."""
    return text.strip()


def normalize(text):
    """Normalize whitespace."""
    return ' '.join(text.split())

