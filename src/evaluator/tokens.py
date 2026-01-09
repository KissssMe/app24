# Token definitions for expression parser

from enum import Enum, auto
from typing import NamedTuple, Union, List


class TokenType(Enum):
    """Types of tokens in expressions."""
    NUMBER = auto()
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    LPAREN = auto()
    RPAREN = auto()
    EOF = auto()


class Token(NamedTuple):
    """A token with type and value."""
    type: TokenType
    value: Union[int, float, str, None]
    position: int = 0


# Token patterns for lexer
TOKEN_PATTERNS = {
    '+': TokenType.PLUS,
    '-': TokenType.MINUS,
    '*': TokenType.MULTIPLY,
    '/': TokenType.DIVIDE,
    '(': TokenType.LPAREN,
    ')': TokenType.RPAREN,
}


def tokenize(expression: str) -> List[Token]:
    """
    Convert expression string into list of tokens.
    
    Args:
        expression: String like "3 + 5 * 2"
        
    Returns:
        List of Token objects
    """
    tokens = []
    i = 0
    
    while i < len(expression):
        char = expression[i]
        
        # Skip whitespace
        if char.isspace():
            i += 1
            continue
        
        # Number
        if char.isdigit() or (char == '-' and (not tokens or tokens[-1].type in 
                                                (TokenType.PLUS, TokenType.MINUS, 
                                                 TokenType.MULTIPLY, TokenType.DIVIDE,
                                                 TokenType.LPAREN))):
            start = i
            if char == '-':
                i += 1
            while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                i += 1
            value = expression[start:i]
            tokens.append(Token(TokenType.NUMBER, float(value) if '.' in value else int(value), start))
            continue
        
        # Operators and parentheses
        if char in TOKEN_PATTERNS:
            tokens.append(Token(TOKEN_PATTERNS[char], char, i))
            i += 1
            continue
        
        raise ValueError(f"Unknown character at position {i}: '{char}'")
    
    tokens.append(Token(TokenType.EOF, None, len(expression)))
    return tokens


def tokens_to_string(tokens: List[Token]) -> str:
    """Convert token list back to string representation."""
    parts = []
    for token in tokens:
        if token.type == TokenType.NUMBER:
            parts.append(str(token.value))
        elif token.type == TokenType.EOF:
            continue
        else:
            parts.append(token.value)
    return ' '.join(parts)

