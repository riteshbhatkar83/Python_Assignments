# 3. Write a program which accepts two numbers
#    and prints addition, subtraction,
#    multiplication and division.

def Addition(no1,no2):
    return no1 + no2

def subtraction(no1,no2):
    return no1 - no2

def multiplication(no1,no2):
    return no1 * no2

def division(no1,no2):
    return no1 // no2

def main():
    No1 = int(input("Enter First Number :"))
    No2 = int(input("Enter Second Number :"))
 
    print("Addition :",Addition(No1,No2))
   
    print("subtraction :",subtraction(No1,No2))
    
    print("multiplication :",multiplication(No1,No2))

    if(No2 == 0):
        print("Division by zero is not possible")
    else:
        print("Division :",division(No1,No2))


if __name__ == "__main__":
    main()

