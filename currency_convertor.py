#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
A Python program that converts Ghana Cedis (GHS) to:
- US Dollar (USD)
- Euro (EUR)
- Chinese Yuan (CNY)
- West African CFA Franc (CFA)

Author: Emmanuel Zoryiku
"""

# Fixed exchange rates 
EXCHANGE_RATE = {
    "USD": 1.2,    # 1 GHS = 1.2 USD
    "EUR": 1.34,   # 1 GHS = 1.34 EUR
    "CNY": 2.34,   # 1 GHS = 2.34 Yuan
    "CFA": 2.45    # 1 GHS = 2.45 CFA
}


def converter(value: float, target: str) -> float:
    """
    Convert Ghana Cedis (GHS) into the target currency.

    Args:
        value (float): Amount in Ghana Cedis
        target (str): Target currency (USD, EUR, CNY, CFA)

    Returns:
        float: Converted amount
    """
    target = target.upper()
    if target in EXCHANGE_RATE:
        return value * EXCHANGE_RATE[target]
    raise ValueError("Unsupported currency! Use USD, EUR, CNY, or CFA.")


def main() -> None:
    """Main function to run the currency converter."""
    print("\n==== Currency Converter ====\n")
    try:
        value = float(input("Enter amount in Ghana Cedis (GHS): "))
        target = input("Enter currency to convert to (USD, EUR, CNY, CFA): ").strip().upper()

        final_amount = converter(value, target)
        print(f"{value:.2f} GHS = {final_amount:.2f} {target}")

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
