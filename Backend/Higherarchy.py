# Mathematical operators ordered by precedence (highest first).
# Parentheses are grouping symbols and are handled separately from binary operators.
OPERATOR_PRECEDENCE = [
    ("!", 4),
    ("**", 3),
    ("*", 2),
    ("//", 2),
    ("/", 2),
    ("%", 2),
    ("+", 1),
    ("-", 1),
]


def get_priority(symbol: str):
    """Return the precedence of an operator symbol."""
    for operator, priority in OPERATOR_PRECEDENCE:
        if operator == symbol:
            return priority
    raise ValueError(f"Unknown operator symbol: {symbol!r}")


#decorator function
def deco(func):
    def wrapper():
        print("was wrapped")
        func()
    return wrapper


#decorator Class
def C_deco(cls):
    class wrapper(cls):
        def inner():
            print("This is wrapped class function something")

    return wrapper



@C_deco
class C():

    @deco
    def FuncTest():
        print("Main function")


