# Expression evaluation engine

from typing import Union, List, Dict, Any, Optional
from .parser import parse_expression, ASTNode, NumberNode, BinaryOpNode, UnaryOpNode


class EvaluationError(Exception):
    """Error during evaluation."""
    pass


def evaluate_node(node: ASTNode) -> Union[int, float]:
    """
    Recursively evaluate an AST node.
    
    Args:
        node: AST node to evaluate
        
    Returns:
        Numeric result
    """
    if isinstance(node, NumberNode):
        return node.value
    
    if isinstance(node, UnaryOpNode):
        operand = evaluate_node(node.operand)
        if node.op == '-':
            return -operand
        raise EvaluationError(f"Unknown unary operator: {node.op}")
    
    if isinstance(node, BinaryOpNode):
        left = evaluate_node(node.left)
        right = evaluate_node(node.right)
        
        if node.op == '+':
            return left + right
        elif node.op == '-':
            return left - right
        elif node.op == '*':
            return left * right
        elif node.op == '/':
            if right == 0:
                raise EvaluationError("Division by zero")
            return left / right
        else:
            raise EvaluationError(f"Unknown operator: {node.op}")
    
    raise EvaluationError(f"Unknown node type: {type(node)}")


def evaluate(expression: str) -> Union[int, float]:
    """
    Evaluate an arithmetic expression.
    
    Supports: +, -, *, /, parentheses, negative numbers
    
    Args:
        expression: String like "3 + 5 * 2"
        
    Returns:
        Numeric result
        
    Examples:
        evaluate("3 + 5") -> 8
        evaluate("10 - 4") -> 6
        evaluate("2 * 3") -> 6
        evaluate("10 / 2") -> 5.0
        evaluate("(2 + 3) * 4") -> 20
    """
    if not expression or not expression.strip():
        raise EvaluationError("Empty expression")
    
    ast = parse_expression(expression)
    return evaluate_node(ast)


def evaluate_all(expressions: List[str]) -> List[Union[int, float, None]]:
    """
    Evaluate multiple expressions.
    
    Args:
        expressions: List of expression strings
        
    Returns:
        List of results (None for failed evaluations)
    """
    results = []
    for expr in expressions:
        try:
            results.append(evaluate(expr))
        except (EvaluationError, Exception):
            results.append(None)
    return results


def safe_evaluate(expression: str, default: Any = None) -> Union[int, float, Any]:
    """
    Evaluate expression with fallback on error.
    """
    try:
        return evaluate(expression)
    except Exception:
        return default


# Operator precedence information (for reference)
OPERATOR_PRECEDENCE = {
    '+': 1,
    '-': 1,
    '*': 2,
    '/': 2,
}


def get_precedence(op: str) -> int:
    """Get precedence level of operator."""
    return OPERATOR_PRECEDENCE.get(op, 0)


# Expression simplification utilities
def is_constant(node: ASTNode) -> bool:
    """Check if node evaluates to a constant."""
    return isinstance(node, NumberNode)


def try_simplify(node: ASTNode) -> ASTNode:
    """
    Try to simplify an AST node.
    
    For example, BinaryOp(Number(2), '+', Number(3)) -> Number(5)
    """
    if isinstance(node, NumberNode):
        return node
    
    if isinstance(node, BinaryOpNode):
        left = try_simplify(node.left)
        right = try_simplify(node.right)
        
        if is_constant(left) and is_constant(right):
            result = evaluate_node(BinaryOpNode(left, node.op, right))
            return NumberNode(result)
        
        return BinaryOpNode(left, node.op, right)
    
    if isinstance(node, UnaryOpNode):
        operand = try_simplify(node.operand)
        if is_constant(operand):
            result = evaluate_node(UnaryOpNode(node.op, operand))
            return NumberNode(result)
        return UnaryOpNode(node.op, operand)
    
    return node

