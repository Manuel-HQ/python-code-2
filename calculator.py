#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A Python program that allows users to perform basic arithmetic
operations: addition, subtraction, multiplication, and division.

Author: Emmanuel Zoryiku
Date: 15th September, 2025
File name: calculator.py
"""




def add(x: float, y: float) -> float:
    """Return the sum of two numbers.

    Args:
        x (float): First number.
        y (float): Second number.

    Returns:
        float: The result of x + y.
    """
    return x + y


def subtract(x: float, y: float) -> float:
    """Return the difference between two numbers.

    Args:
        x (float): First number.
        y (float): Second number.

    Returns:
        float: The result of x - y.
    """
    return x - y


def multiply(x: float, y: float) -> float:
    """Return the product of two numbers.

    Args:
        x (float): First number.
        y (float): Second number.

    Returns:
        float: The result of x * y.
    """
    return x * y


def divide(x: float, y: float) -> float | str:
    """Return the division of two numbers.

    Args:
        x (float): Numerator.
        y (float): Denominator.

    Returns:
        float | str: The result of x / y,
        or an error message if division by zero is attempted.
    """
    if y == 0:
        return "Error: Division by zero"
    return x / y


if __name__ == "__main__":
    print("=== Simple Calculator ===")
    print("Choose operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

    op = input("Enter your choice (+, -, *, /): ")
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        exit(1)

    if op == '+':
        result = add(a, b)
    elif op == '-':
        result = subtract(a, b)
    elif op == '*':
        result = multiply(a, b)
    elif op == '/':
        result = divide(a, b)
    else:
        result = "Invalid operator"

    print("Result:", result)
