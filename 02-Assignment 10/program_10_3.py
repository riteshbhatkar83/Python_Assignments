# 3. Write a program which accepts one number and
#    prints factorial of that number.
#
# Input  : 5
# Output : 120

def Factorial(no):
    fact = 1
    for i in range(1,no+1):
        fact = fact * i

    return fact


def main():
    NO= int(input("Enter your Number : "))

    Ret = Factorial(NO)

    print("Factorial is :", Ret)

if __name__ == "__main__":
    main()