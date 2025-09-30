#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""
A simple program to determine if a number is prime.

Author: Emmanuel Zoryiku
Date: 14-08-2025
Name: prime.py

A prime number is greater than 1 and divisible only by 1 and itself.
"""

while True:
    number = input("Enter a number to check if it's prime (or 'q' to quit): ")

    if number.lower() == 'q':
        print("Goodbye!")
        break

    try:
        number = int(number)

        # Handle zero and negatives
        if number <= 1:
            print(f"{number} is not a prime number.\n")
            continue

        # Check prime
        is_prime = True
        for i in range(2, int(number ** 0.5) + 1):
            if number % i == 0:
                is_prime = False
                break

        if is_prime:
            print(f"{number} is a prime number.\n")
        else:
            print(f"{number} is not a prime number.\n")

    except ValueError:
        print("Invalid input. Please enter a valid number.\n")
