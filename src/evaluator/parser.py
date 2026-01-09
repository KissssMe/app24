# Expression parser

from typing import List, Union, Tuple, Optional
from .tokens import Token, TokenType, tokenize


class ParseError(Exception):
    """Error during parsing."""
    pass


class ASTNode:
    """Base class for AST nodes."""
    pass


class NumberNode(ASTNode):
    """Represents a number literal."""
    def __init__(self, value: Union[int, float]):
        self.value = value
    
    def __repr__(self):
        return f"Number({self.value})"


class BinaryOpNode(ASTNode):
    """Represents a binary operation."""
    def __init__(self, left: ASTNode, op: str, right: ASTNode):
        self.left = left
        self.op = op
        self.right = right
    
    def __repr__(self):
        return f"BinaryOp({self.left}, '{self.op}', {self.right})"


class UnaryOpNode(ASTNode):
    """Represents a unary operation."""
    def __init__(self, op: str, operand: ASTNode):
        self.op = op
        self.operand = operand
    
    def __repr__(self):
        return f"UnaryOp('{self.op}', {self.operand})"


class Parser:
    """
    Recursive descent parser for arithmetic expressions.
    
    Grammar:
        expression -> term (('+' | '-') term)*
        term -> factor (('*' | '/') factor)*
        factor -> NUMBER | '(' expression ')' | '-' factor
    """
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def current_token(self) -> Token:
        """Get current token."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]  # EOF
    
    def consume(self, expected_type: Optional[TokenType] = None) -> Token:
        """Consume current token and advance."""
        token = self.current_token()
        if expected_type and token.type != expected_type:
            raise ParseError(f"Expected {expected_type}, got {token.type}")
        self.pos += 1
        return token
    
    def parse(self) -> ASTNode:
        """Parse the expression and return AST."""
        result = self.expression()
        if self.current_token().type != TokenType.EOF:
            raise ParseError(f"Unexpected token: {self.current_token()}")
        return result
    
    def expression(self) -> ASTNode:
        """Parse expression: term (('+' | '-') term)*"""
        left = self.term()
        
        while self.current_token().type in (TokenType.PLUS, TokenType.MINUS):
            op_token = self.consume()
            right = self.term()
            left = BinaryOpNode(left, op_token.value, right)
        
        return left
    
    def term(self) -> ASTNode:
        """Parse term: factor (('*' | '/') factor)*"""
        left = self.factor()
        
        while self.current_token().type in (TokenType.MULTIPLY, TokenType.DIVIDE):
            op_token = self.consume()
            right = self.factor()
            left = BinaryOpNode(left, op_token.value, right)
        
        return left
    
    def factor(self) -> ASTNode:
        """Parse factor: NUMBER | '(' expression ')' | '-' factor"""
        token = self.current_token()
        
        if token.type == TokenType.NUMBER:
            self.consume()
            return NumberNode(token.value)
        
        if token.type == TokenType.LPAREN:
            self.consume()
            node = self.expression()
            self.consume(TokenType.RPAREN)
            return node
        
        if token.type == TokenType.MINUS:
            self.consume()
            operand = self.factor()
            return UnaryOpNode('-', operand)
        
        raise ParseError(f"Unexpected token in factor: {token}")


def parse_expression(expr: str) -> ASTNode:
    """
    Parse an expression string into an AST.
    
    Args:
        expr: Expression string like "3 + 5 * 2"
        
    Returns:
        Root AST node
    """
    tokens = tokenize(expr)
    parser = Parser(tokens)
    return parser.parse()


def ast_to_string(node: ASTNode) -> str:
    """Convert AST back to expression string."""
    if isinstance(node, NumberNode):
        return str(node.value)
    elif isinstance(node, BinaryOpNode):
        left = ast_to_string(node.left)
        right = ast_to_string(node.right)
        return f"({left} {node.op} {right})"
    elif isinstance(node, UnaryOpNode):
        operand = ast_to_string(node.operand)
        return f"({node.op}{operand})"
    else:
        return str(node)

