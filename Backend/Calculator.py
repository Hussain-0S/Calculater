"""Expression tokenization and precedence-aware calculator."""

from dataclasses import dataclass
import math
from typing import Callable

from Backend.Functions import (
    acos, asin, atan, cbrt, cos, divide, factorial, floor_divide, modulo, multiply,
    power, root, sin, sqrt, subtract, sum, tan,
)
from Backend.Higherarchy import OPERATOR_PRECEDENCE, get_priority


# Decorator that auto sets up __init__ and other boilerplate code
@dataclass(frozen=True) #Frozen makes the objects read-only.
class Token:
    kind: str
    value: str
    index: int


@dataclass(frozen=True)
class _Lambda:
    parameter: str
    body: tuple[Token, ...]
    environment: dict[str, float]


@dataclass(frozen=True)
class _BuiltinFunction:
    name: str
    function: Callable[..., float]
    arity: int


_OPERATIONS = {
    "+": sum,
    "-": subtract,
    "*": multiply,
    "//": floor_divide,
    "/": divide,
    "%": modulo,
    "**": power,
}
_BUILTIN_FUNCTIONS = {
    "sin": _BuiltinFunction("sin", sin, 1),
    "cos": _BuiltinFunction("cos", cos, 1),
    "tan": _BuiltinFunction("tan", tan, 1),
    "asin": _BuiltinFunction("asin", asin, 1),
    "acos": _BuiltinFunction("acos", acos, 1),
    "atan": _BuiltinFunction("atan", atan, 1),
    "sqrt": _BuiltinFunction("sqrt", sqrt, 1),
    "cbrt": _BuiltinFunction("cbrt", cbrt, 1),
    "root": _BuiltinFunction("root", root, 2),
    "factorial": _BuiltinFunction("factorial", factorial, 1),
}
_OPERATOR_SYMBOLS = tuple(
    sorted((symbol for symbol, _ in OPERATOR_PRECEDENCE), key=len, reverse=True)
)


def _tokenize(expression: str) -> list[Token]:
    if not isinstance(expression, str):
        raise TypeError("Expression must be a string")

    tokens: list[Token] = []
    index = 0
    while index < len(expression):
        char = expression[index]
        
        # skips if blank
        if char.isspace():
            index += 1
            continue
        
        if char.isdigit() or char == ".":
            start = index
            dots = 0
            digits = 0
            while index < len(expression) and (
                expression[index].isdigit() or expression[index] == "."
            ):
                if expression[index] == ".":
                    dots += 1
                else:
                    digits += 1
                index += 1
            if dots > 1 or digits == 0:
                raise ValueError(f"Invalid number at index {start}")
            tokens.append(Token("number", expression[start:index], start))
            continue
        if char.isalpha() or char == "_":
            start = index
            index += 1
            while index < len(expression) and (expression[index].isalnum() or expression[index] == "_"):
                index += 1
            tokens.append(Token("name", expression[start:index], start))
            continue
        if char == "(":
            tokens.append(Token("left_paren", char, index))
            index += 1
            continue
        if char == ")":
            tokens.append(Token("right_paren", char, index))
            index += 1
            continue
        if char == ":":
            tokens.append(Token("colon", char, index))
            index += 1
            continue
        if char == ",":
            tokens.append(Token("comma", char, index))
            index += 1
            continue

        operator = next(
            (symbol for symbol in _OPERATOR_SYMBOLS if expression.startswith(symbol, index)),
            None,
        )
        if operator is None:
            raise ValueError(f"Unexpected character {char!r} at index {index}")
        tokens.append(Token("operator", operator, index))
        index += len(operator)

    if not tokens:
        raise ValueError("Expression cannot be empty")
    return tokens


def find_operators(expression: str) -> list[dict[str, int | str]]:
    """Return each operator's character index, symbol, and configured priority."""
    return [
        {"index": token.index, "value": token.value, "priority": get_priority(token.value)}
        for token in _tokenize(expression)
        if token.kind == "operator"
    ]


class _Parser:
    def __init__(self, tokens: list[Token], environment: dict[str, float] | None = None):
        self.tokens = tokens
        self.position = 0
        self.environment = environment or {}

    def _peek(self) -> Token | None:
        return self.tokens[self.position] if self.position < len(self.tokens) else None

    def _take(self) -> Token:
        token = self._peek()
        if token is None:
            raise ValueError("Expected a number or parenthesized expression")
        self.position += 1
        return token

    def _lambda_body(self) -> tuple[Token, ...]:
        """Capture a lambda body up to its enclosing call/parenthesis boundary."""
        start = self.position
        depth = 0
        while self.position < len(self.tokens):
            token = self.tokens[self.position]
            if token.kind == "left_paren":
                depth += 1
            elif token.kind == "right_paren":
                if depth == 0:
                    break
                depth -= 1
            elif token.kind == "comma" and depth == 0:
                break
            self.position += 1
        body = tuple(self.tokens[start:self.position])
        if not body:
            raise ValueError("Lambda expression must have a body")
        return body

    def _call(self, function: object) -> float:
        opening = self._take()
        if opening.kind != "left_paren":
            raise ValueError(f"Expected '(' at index {opening.index}")
        arguments: list[float] = []
        if self._peek() is not None and self._peek().kind != "right_paren":
            while True:
                argument = self.parse_expression()
                if not isinstance(argument, (int, float)):
                    raise ValueError("Function arguments must evaluate to numbers")
                arguments.append(float(argument))
                if self._peek() is None or self._peek().kind != "comma":
                    break
                self._take()
        closing = self._take()
        if closing.kind != "right_paren":
            raise ValueError(f"Expected ')' at index {closing.index}")
        if isinstance(function, _Lambda):
            if len(arguments) != 1:
                raise ValueError("A lambda requires exactly one argument")
            local_environment = dict(function.environment)
            local_environment[function.parameter] = arguments[0]
            parser = _Parser(list(function.body), local_environment)
            result = parser.parse_expression()
            if parser.position != len(parser.tokens):
                token = parser.tokens[parser.position]
                raise ValueError(f"Unexpected token {token.value!r} in lambda body")
        elif isinstance(function, _BuiltinFunction):
            if len(arguments) != function.arity:
                raise ValueError(
                    f"{function.name}() expects {function.arity} argument(s), got {len(arguments)}"
                )
            result = function.function(*arguments)
        else:
            raise ValueError("Only supported functions and lambdas can be called")
        if not isinstance(result, (int, float)):
            raise ValueError("Function result must be a real number")
        if isinstance(result, float) and not math.isfinite(result):
            raise OverflowError("The result is outside the supported numeric range")
        return result

    def _apply_operator(self, symbol: str, left: float, right: float) -> float:
        """Apply a binary operator and reject unsupported results."""
        result = _OPERATIONS[symbol](left, right)
        if isinstance(result, complex):
            raise ValueError("Complex results are not supported")
        if isinstance(result, float) and not math.isfinite(result):
            raise OverflowError("The result is outside the supported numeric range")
        return result

    def parse_expression(self):
        """Parse addition and subtraction, the lowest-priority operations."""
        value = self._parse_multiplication()
        while self._peek() is not None and self._peek().kind == "operator":
            symbol = self._peek().value
            if symbol not in ("+", "-"):
                break
            self._take()
            right = self._parse_multiplication()
            if not isinstance(value, (int, float)) or not isinstance(right, (int, float)):
                raise ValueError("Operators require numeric operands")
            value = self._apply_operator(symbol, value, right)
        return value

    def _parse_multiplication(self):
        """Parse multiplication, division, floor division, and modulo."""
        value = self._parse_unary()
        while self._peek() is not None and self._peek().kind == "operator":
            symbol = self._peek().value
            if symbol not in ("*", "/", "//", "%"):
                break
            self._take()
            right = self._parse_unary()
            if not isinstance(value, (int, float)) or not isinstance(right, (int, float)):
                raise ValueError("Operators require numeric operands")
            value = self._apply_operator(symbol, value, right)
        return value

    def _parse_unary(self):
        """Parse unary signs; exponentiation binds more tightly than a leading minus."""
        token = self._peek()
        if token is not None and token.kind == "operator" and token.value in ("+", "-"):
            self._take()
            value = self._parse_unary()
            if not isinstance(value, (int, float)):
                raise ValueError("Unary signs require a numeric operand")
            return value if token.value == "+" else -value
        return self._parse_power()

    def _parse_power(self):
        """Parse powers from right to left, so 2 ** 3 ** 2 means 2 ** (3 ** 2)."""
        left = self._parse_postfix()
        token = self._peek()
        if token is not None and token.kind == "operator" and token.value == "**":
            self._take()
            right = self._parse_unary()
            if not isinstance(left, (int, float)) or not isinstance(right, (int, float)):
                raise ValueError("Operators require numeric operands")
            return self._apply_operator("**", left, right)
        return left

    def _parse_postfix(self):
        """Parse a primary value followed by function calls or factorial marks."""
        value = self._parse_primary()
        while self._peek() is not None:
            token = self._peek()
            if token.kind == "left_paren" and isinstance(value, (_Lambda, _BuiltinFunction)):
                value = self._call(value)
            elif token.kind == "operator" and token.value == "!":
                self._take()
                if not isinstance(value, (int, float)):
                    raise ValueError("Factorial requires a numeric operand")
                value = factorial(value)
            else:
                break
        return value

    def _parse_primary(self):
        """Parse a number, name, lambda, or parenthesized expression."""
        token = self._take()
        if token.kind == "number":
            return float(token.value)

        if token.kind == "name" and token.value == "lambda":
            parameter = self._take()
            if parameter.kind != "name" or parameter.value == "lambda":
                raise ValueError(f"Expected a lambda parameter at index {parameter.index}")
            colon = self._take()
            if colon.kind != "colon":
                raise ValueError(f"Expected ':' after lambda parameter at index {colon.index}")
            return _Lambda(parameter.value, self._lambda_body(), dict(self.environment))

        if token.kind == "name":
            if token.value in _BUILTIN_FUNCTIONS:
                return _BUILTIN_FUNCTIONS[token.value]
            if token.value in self.environment:
                return self.environment[token.value]
            raise ValueError(f"Unknown name {token.value!r} at index {token.index}")

        if token.kind == "left_paren":
            value = self.parse_expression()
            closing = self._take()
            if closing.kind != "right_paren":
                raise ValueError(f"Expected ')' at index {closing.index}")
            return value

        raise ValueError(f"Expected a number at index {token.index}")


def calculate(expression: str) -> int | float:
    """Evaluate an arithmetic expression using the hierarchy in Higherarchy.py."""
    tokens = _tokenize(expression)
    parser = _Parser(tokens)
    result = parser.parse_expression()
    if parser.position != len(tokens):
        token = tokens[parser.position]
        if token.kind == "right_paren":
            raise ValueError(f"Unmatched ')' at index {token.index}")
        raise ValueError(f"Unexpected token {token.value!r} at index {token.index}")
    if isinstance(result, (_Lambda, _BuiltinFunction)):
        raise ValueError("Function expression must be called with its argument(s)")
    if isinstance(result, float) and result.is_integer():
        return int(result)
    return result
