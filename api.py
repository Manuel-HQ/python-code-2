#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Real-Time Currency Converter

This program fetches live exchange rates from ExchangeRate-API
(https://api.exchangerate-api.com) and converts an amount between
two currencies.

Features:
- Prompts user for input currency, output currency, and amount.
- Fetches the latest rates from the API.
- Displays the converted amount with the exchange rate.
- Handles errors gracefully.

Author: Emmanuel
"""

import requests


def fetch_rates(base_currency: str) -> dict:
    """
    Fetch exchange rates for the given base currency.

    Args:
        base_currency (str): The currency code (e.g., "USD", "EUR").

    Returns:
        dict: Dictionary of exchange rates.

    Raises:
        Exception: If request fails or response is invalid.
    """
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency.upper()}"
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        raise Exception("Failed to fetch exchange rates.")

    data = response.json()
    if "rates" not in data:
        raise Exception("Invalid API response.")
    return data["rates"]


def convert_currency(amount: float, from_currency: str, to_currency: str) -> float:
    """
    Convert currency using real-time exchange rates.

    Args:
        amount (float): The amount of money.
        from_currency (str): The source currency code.
        to_currency (str): The target currency code.

    Returns:
        float: The converted amount.
    """
    rates = fetch_rates(from_currency)
    if to_currency.upper() not in rates:
        raise ValueError(f"Unsupported currency: {to_currency}")

    rate = rates[to_currency.upper()]
    return amount * rate, rate


def main() -> None:
    """Main function to run the currency converter."""
    print("=== Real-Time Currency Converter ===")

    try:
        from_currency = input("Enter source currency (e.g., USD, GHS): ").strip().upper()
        to_currency = input("Enter target currency (e.g., EUR, CNY): ").strip().upper()
        amount = float(input("Enter amount: "))

        converted, rate = convert_currency(amount, from_currency, to_currency)
        print(
            f"\n{amount:.2f} {from_currency} = {converted:.2f} {to_currency}"
            f"\n(Exchange rate: 1 {from_currency} = {rate:.4f} {to_currency})"
        )

    except ValueError as error:
        print(f"Value error: {error}")
    except requests.exceptions.RequestException:
        print("Network error: Could not connect to the API.")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
