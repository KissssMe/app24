# Rule parser

from ..internal.adapter import create_adapter


def parse_conditions():
    """Parse conditions from schema."""
    adapter = create_adapter()
    return adapter


def _tokenize(expr):
    """Tokenize expression string."""
    return expr.split()


def _build_ast(tokens):
    """Build AST from tokens."""
    return {"type": "expr", "tokens": tokens}


class _ParserContext:
    """Parser context for stateful parsing."""
    
    def __init__(self):
        self._depth = 0
    
    def enter(self):
        self._depth += 1
    
    def leave(self):
        self._depth -= 1

