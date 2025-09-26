#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A simple CLI-based To-Do List manager.

Features:
- View tasks
- Add tasks
- Delete tasks
- Exit the program

Author: Emmanuel Zoryiku
Date: 26th September, 2025
File name: todo_list.py
"""

todo_list = []


def show_task() -> None:
    """Display all tasks in the to-do list."""
    if not todo_list:
        print("You have no to-do tasks listed. Goodbye")
    for i, todo in enumerate(todo_list, 1):
        print(f"{i}: {todo}")


def add_todo(todo: str) -> None:
    """Add a task to the to-do list.

    Args:
        todo (str): The task to add.
    """
    todo_list.append(todo)
    print(f"{todo} added successfully")


def delete_todo(indx: int) -> None:
    """Delete a task from the to-do list by its index.

    Args:
        indx (int): The index of the task to delete.
    """
    if indx < 1 or indx > len(todo_list):
        print("Invalid Input")
    else:
        removed = todo_list.pop(indx - 1)
        print(f"\n{removed} deleted\n")


def main() -> None:
    """Run the To-Do List manager program."""
    while True:
        print("\nTo-Do List Management\n")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Quit\n")

        opt = input("Enter your option: ")

        if opt == "1":
            show_task()

        elif opt == "2":
            todo = input("Enter your task: ")
            add_todo(todo)

        elif opt == "3":
            show_task()
            try:
                indx = int(input("Enter index to delete: "))
                delete_todo(indx)
            except ValueError:
                print("Invalid input. Please enter a number.")

        elif opt == "4":
            print("Goodbye")
            break

        else:
            print("Invalid Option")


if __name__ == "__main__":
    main()
