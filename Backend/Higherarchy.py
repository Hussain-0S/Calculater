# Mathematical operators ordered by precedence (highest first).
# Parentheses are grouping symbols and are handled separately from binary operators.
OPERATOR_PRECEDENCE = [
    ("**", 3),
    ("*", 2),
    ("/", 2),
    ("+", 1),
    ("-", 1),
]


def get_priority(symbol: str) -> int:
    """Return the precedence of an operator symbol."""
    for operator, priority in OPERATOR_PRECEDENCE:
        if operator == symbol:
            return priority
    raise ValueError(f"Unknown operator symbol: {symbol!r}")

