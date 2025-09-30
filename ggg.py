#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Student Records Manager

This program:
- Loads student data from a CSV file
- Displays all records
- Allows sorting by any column (Name, ID, GPA)
- Allows searching by Name or ID
- Handles errors gracefully
- Saves results to a new CSV file

Author: Emmanuel
"""

import csv
import sys


def load_data(filename: str) -> list:
    """Load data from a CSV file into a list of dictionaries."""
    try:
        with open(filename, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)


def display_records(records: list) -> None:
    """Display all student records."""
    if not records:
        print("No records found.")
        return
    print("\n=== Student Records ===")
    for row in records:
        print(row)


def sort_records(records: list, column: str) -> list:
    """Sort records by a given column."""
    try:
        return sorted(records, key=lambda x: x[column])
    except KeyError:
        print(f"Invalid column: {column}")
        return records


def search_records(records: list, column: str, value: str) -> list:
    """Search records by a given column and value."""
    try:
        results = [row for row in records if row[column].lower() == value.lower()]
        if not results:
            print(f"No records found for {column} = {value}")
        return results
    except KeyError:
        print(f"Invalid column: {column}")
        return []


def save_records(records: list, filename: str) -> None:
    """Save records into a new CSV file."""
    if not records:
        print("No records to save.")
        return
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    print(f"Results saved to {filename}")


def main() -> None:
    """Main function to manage student records."""
    filename = input("Enter CSV filename (e.g., students.csv): ").strip()
    records = load_data(filename)

    while True:
        print("\n=== Menu ===")
        print("1. Display all records")
        print("2. Sort records by column")
        print("3. Search records")
        print("4. Save records to new CSV")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            display_records(records)

        elif choice == "2":
            column = input("Enter column to sort by (Name, ID, GPA): ").strip()
            records = sort_records(records, column)
            display_records(records)

        elif choice == "3":
            column = input("Search by column (Name, ID): ").strip()
            value = input("Enter value to search: ").strip()
            results = search_records(records, column, value)
            display_records(results)

        elif choice == "4":
            out_file = input("Enter output filename (e.g., results.csv): ").strip()
            save_records(records, out_file)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
