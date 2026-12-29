# 1. Write a lambda function which accepts one number
#    and returns square of that number.

Square = lambda no:no**2

def main():
    No = int(input("Enter the number : "))

    Ret = Square(No)
    print(f"The square is : {Ret}")

if __name__ == "__main__":
    main()