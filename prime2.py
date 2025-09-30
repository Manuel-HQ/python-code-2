#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Prime Number Checker (Simple Logic)

This program asks the user to enter a number and determines whether
it is a prime number or not, using a basic loop.

Author: Emmanuel
"""

def is_prime(n: int) -> bool:
    """
    Check if a number is prime using simple division test.

    Args:
        n (int): The number to check.

    Returns:
        bool: True if prime, False otherwise.
    """
    if n <= 1:
        return False

    # Check divisibility from 2 up to n-1
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def main() -> None:
    """Main function to run the prime number checker."""
    try:
        number = int(input("Enter a number: "))
        if is_prime(number):
            print(f"{number} is a Prime number ✅")
        else:
            print(f"{number} is NOT a Prime number ❌")
    except ValueError:
        print("Invalid input! Please enter an integer.")


if __name__ == "__main__":
    main()
