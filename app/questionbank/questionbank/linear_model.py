"""Exact mathematics for equations in one variable.

Role: clean, contracts · Part of: questionbank/linear · Pure

Expressions retain their original structure as plain mathematical text.
The evaluator separately reduces each side to ax + b using Fractions.
Only linear arithmetic with explicit multiplication is accepted.

Examples:
    equation("3*(x + 2)", "18")
    equation("(2*x - 1)/3", "(x + 5)/2")
    equation("2*(x + 3)", "2*x + 6")

The returned records contain only JSON-compatible values.
"""

import ast
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache


# ---- Exact linear arithmetic ------------------------------------------


@dataclass(frozen=True)
class Linear:
    """The expression coefficient times x plus constant."""

    coefficient: Fraction
    constant: Fraction

    def __post_init__(self):
        for name in ("coefficient", "constant"):
            value = getattr(self, name)
            if isinstance(value, (float, bool)):
                raise TypeError("Use integers, Fractions or decimal strings")
            object.__setattr__(self, name, Fraction(value))

    def __add__(self, other):
        return Linear(
            self.coefficient + other.coefficient,
            self.constant + other.constant,
        )

    def __neg__(self):
        return Linear(-self.coefficient, -self.constant)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if self.coefficient and other.coefficient:
            raise ValueError("A product of variable terms is not linear")
        return Linear(
            self.coefficient * other.constant
            + other.coefficient * self.constant,
            self.constant * other.constant,
        )

    def __truediv__(self, other):
        if other.coefficient:
            raise ValueError("A variable denominator is not linear")
        if not other.constant:
            raise ValueError("Cannot divide by zero")
        return Linear(
            self.coefficient / other.constant,
            self.constant / other.constant,
        )

    def at(self, value):
        """Evaluate exactly at a supplied rational value."""
        if isinstance(value, (float, bool)):
            raise TypeError("Use an exact value")
        return self.coefficient * Fraction(value) + self.constant

    def record(self):
        return {
            "coefficient": str(self.coefficient),
            "constant": str(self.constant),
        }


# ---- Read a restricted mathematical expression ------------------------


def reduce_expression(source):
    """Reduce authored arithmetic without executing arbitrary Python."""
    if not isinstance(source, str) or not source.strip():
        raise ValueError("Expected a mathematical expression")
    source = source.strip()
    if len(source) > 500:
        raise ValueError("Expression is too long")
    return reduced(source)


@lru_cache(maxsize=4096)
def reduced(source):
    """The same text always reduces to the same Linear, which cannot change."""
    try:
        tree = ast.parse(source, mode="eval")
    except SyntaxError as error:
        raise ValueError("Invalid expression: " + source) from error

    def visit(node):
        if isinstance(node, ast.Name) and node.id == "x":
            return Linear(1, 0)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numerical constants are supported")
            literal = ast.get_source_segment(source, node)
            if not literal or any(c not in "0123456789." for c in literal):
                raise ValueError("Use ordinary integer or decimal notation")
            return Linear(0, Fraction(literal))

        if isinstance(node, ast.UnaryOp):
            value = visit(node.operand)
            if isinstance(node.op, ast.USub):
                return -value
            if isinstance(node.op, ast.UAdd):
                return value

        if isinstance(node, ast.BinOp):
            left = visit(node.left)
            right = visit(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right

        raise ValueError("Unsupported linear expression: " + source)

    return visit(tree.body)


# ---- Mathematical truth -----------------------------------------------


def solve(left, right):
    """Classify the solution set of two reduced linear expressions."""
    difference = left - right
    if not difference.coefficient:
        return {
            "kind": "none" if difference.constant else "all",
            "value": None,
        }

    value = -difference.constant / difference.coefficient
    return {"kind": "unique", "value": str(value)}


def equation(left, right):
    """Preserve the authored sides, reduced sides and exact solution."""
    lhs = reduce_expression(left)
    rhs = reduce_expression(right)
    return {
        "left": left,
        "right": right,
        "reduced_left": lhs.record(),
        "reduced_right": rhs.record(),
        "solution": solve(lhs, rhs),
    }


def satisfies(record, value):
    """Check a candidate against both original sides."""
    left = reduce_expression(record["left"])
    right = reduce_expression(record["right"])
    return left.at(value) == right.at(value)


def equivalent(first, second):
    """Two equations are equivalent when their solution sets agree."""
    return first["solution"] == second["solution"]