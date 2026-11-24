import math



""" OPERATORS """

def sum(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return a ** b


def factorial(a):
    i = 1
    ans = a
    while i <= (a-1):
        ans = ans * (a-i)
        i+=1
    return ans



""" FUNCTIONS """
# All in Radiants

def sqrt(a):
    return math.sqrt(a)


def sin(a):
    return math.sin(a)


def cos(a):
    return math.cos(a)


def tan(a):
    return math.tan(a)


def sec(a):
    return 1 / math.cos(a)


def csc(a):
    return 1 / math.sin(a)


def cot(a):
    return 1 / math.tan(a)


def asin(a):
    return math.asin(a)


def acos(a):
    return math.acos(a)


def atan(a):
    return math.atan(a)


def asec(a):
    return math.acos(1 / a)


def acsc(a):
    return math.asin(1 / a)


def acot(a):
    return math.atan(1 / a)


def ln(a):
    return math.log(a)

def log(a):
    return math.log10(a)

