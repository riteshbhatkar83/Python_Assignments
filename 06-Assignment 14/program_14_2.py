# 2. Write a lambda function which accepts one number
#    and returns cube of that number.

Cube = lambda no:no**3

def main():
    No = int(input("Enter the Number : "))
    Ret = Cube(No)
    print(f"Cunbe is {Ret}")


if __name__ == "__main__" :
    main()