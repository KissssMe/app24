# Sanitization utilities

def sanitize_input(text):
    """Sanitize input text."""
    if not text:
        return ""
    return text.strip()


def clean_output(result):
    """Clean output result."""
    return result.strip() if result else ""
