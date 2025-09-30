#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
A Python program that shows different car models being sold in a car shop.
Author: Emmanuel Zoryiku
"""

class Car:
    """Represents a Car with brand, model, and price."""

    def __init__(self, brand: str, model: str, price: float):
        self.brand = brand
        self.model = model
        self.price = price

    def display_info(self):
        """Print details of the car."""
        print(f"Brand: {self.brand}, Model: {self.model}, Price: ${self.price:,.2f}")


class CarShop:
    """Represents a car shop with multiple car models."""

    def __init__(self, shop_name: str):
        self.shop_name = shop_name
        self.cars = []

    def add_car(self, car: Car):
        """Add a new car to the shop."""
        self.cars.append(car)

    def show_cars(self):
        """Display all car models in the shop."""
        print(f"\n=== {self.shop_name} Car Models ===")
        if not self.cars:
            print("No cars available in the shop.")
        else:
            for car in self.cars:
                car.display_info()


def main():
    shop = CarShop("Emmanuel's Auto Shop")

    # Adding cars
    shop.add_car(Car("Toyota", "Corolla", 25000))
    shop.add_car(Car("Honda", "Civic", 27000))
    shop.add_car(Car("Nissan", "Altima", 30000))
    shop.add_car(Car("BMW", "X5", 55000))
    shop.add_car(Car("Mercedes", "C-Class", 60000))

    # Show cars in shop
    shop.show_cars()


if __name__ == "__main__":
    main()
