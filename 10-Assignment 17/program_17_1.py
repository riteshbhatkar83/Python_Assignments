# Create one module named as Arithmetic which contains
# 4 functions as Add() for addition, Sub() for subtraction,
# Mult() for multiplication and Div() for division.
#
# All functions accept two parameters as numbers and
# perform the operation.
#
# Write one Python program which calls all the functions
# from Arithmetic module by accepting parameters from user.

from Arithmetic import *

def main():
    No1 = int(input("Enter Number :"))
    No2 = int(input("Enter Number :"))

    print("addition is ",addition(No1 , No2))
    print("subtraction is ",subtraction(No1 , No2))
    print("multiplication is ",multiplication(No1 , No2))

    if No2 != 0:
        print("division is ",division(No1 , No2))
    else:
        print("Division by zero is not possible")
    

if __name__ == "__main__":
    main()