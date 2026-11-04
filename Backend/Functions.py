"""Arithmetic and mathematical functions supported by the calculator."""

import math


def sum(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def floor_divide(a, b):
    return a // b


def modulo(a, b):
    return a % b


def power(a, b):
    return a ** b


def factorial(value):
    if value < 0 or not float(value).is_integer():
        raise ValueError("Factorial requires a non-negative integer")
    return math.factorial(int(value))


def sqrt(value):
    return math.sqrt(value)


def cbrt(value):
    return math.copysign(abs(value) ** (1 / 3), value)


def root(value, degree):
    if degree == 0:
        raise ValueError("Root degree cannot be zero")
    if value < 0:
        if not float(degree).is_integer() or int(degree) % 2 == 0:
            raise ValueError("Negative numbers require an odd integer root degree")
        return -((-value) ** (1 / degree))
    return value ** (1 / degree)


def sin(value):
    """Return sine of an angle measured in degrees."""
    return math.sin(math.radians(value))


def cos(value):
    """Return cosine of an angle measured in degrees."""
    return math.cos(math.radians(value))


def tan(value):
    """Return tangent of an angle measured in degrees."""
    return math.tan(math.radians(value))


def asin(value):
    """Return the inverse sine angle in degrees."""
    return math.degrees(math.asin(value))


def acos(value):
    """Return the inverse cosine angle in degrees."""
    return math.degrees(math.acos(value))


def atan(value):
    """Return the inverse tangent angle in degrees."""
    return math.degrees(math.atan(value))
