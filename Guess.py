#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A Python program for a number guessing game.

The program generates a random number between 1 and 100.
The player has 7 attempts to guess it, with hints provided
after each guess.

Author: Emmanuel Zoryiku
Date: 26th September, 2025
File name: Guess.py
"""

import random


def main():
    """Run the number guessing game."""
    number = random.randint(1, 100)
    attempts = 0
    max_attempt = 7

    print("Guess The Number (1 to 100)\n")

    while attempts < max_attempt:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Guess the number: "))
            attempts += 1

            if guess == number:
                print("You guessed right!\n")
                break
            elif guess < number:
                print("Too low\n")
            elif guess > number:
                print("Too high\n")

        except ValueError:
            print("Enter a valid number")

    if attempts == max_attempt and guess != number:
        print(f"Out of attempts! The number was {number}")


if __name__ == "__main__":
    main()
