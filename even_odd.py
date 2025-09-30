#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
A python program that users if a number is odd or even

Author : Emmanuel Zoryiku
'''

def check_even_or_odd(value: int) -> None:
    '''
    Check for even or odd
    '''
    if value % 2 == 0 :
        print(f"{value} is even")
    else:
        print(f"{value} is odd")
        
def main() -> None:
    '''
    Runs the main program
    '''
    print("===Even and odd number cherker===")   
    
    try:
        value = int(input("Enter your number: "))
        
        check_even_or_odd(value)
    except ValueError:
        print("Invalid input.")    
        
if __name__ == '__main__':
    main()            