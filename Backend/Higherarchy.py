operators = [
    ("**", 3),
    ("*", 2),
    ("/", 2),
    ("+", 1),
    ("-", 1),
]


def get_priority(symbol: str) -> int:
    """Return the precedence of an operator symbol."""
    for operator, priority in operators:
        if operator == symbol:
            return priority
    raise ValueError(f"Unknown operator symbol: {symbol!r}")

