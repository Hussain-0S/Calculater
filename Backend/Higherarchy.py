import math

operators = [
    ("!", 4),
    ("**", 3),
    ("NEGATE",2.5),
    ("*", 2),
    ("/", 2),
    ("+", 1),
    ("-", 1),
]

Functions = [
    ("sqrt", 5),
    ("sin", 5),
    ("cos", 5),
    ("tan", 5),
    ("sec", 5),
    ("csc", 5),
    ("cot", 5),
    ("asin", 5),
    ("acos", 5),
    ("atan", 5),
    ("asec", 5),
    ("acsc", 5),
    ("acot", 5),
    ("ln", 5),
    ("log", 5)
]

aliases = {
    "^": "**",
    "x": "*",
    "x": "*",
    "÷": "/",
}


fixed_values = {
    "e" : math.e ,
    "Pi" : math.pi,
    "pi" : math.pi,
    "PI" : math.pi,
    "pI" : math.pi,
}





def get_priority(symbol: str) -> int:
    """Return the precedence of an operator symbol."""
    for operator, priority in operators:
        if operator == symbol:
            return priority
    raise ValueError(f"Unknown operator symbol: {symbol!r}")


def get_operators():
    single = []
    double = []
    for i in operators :
        if len(i[0]) > 1 :
         double.append(i[0])
        else : single.append(i[0])

    return single,double


def get_functions():
    func = []
    for i in Functions:
        func.append(i[0])

    return func

def get_aliases():
    return aliases

def get_fxd():
    return fixed_values
