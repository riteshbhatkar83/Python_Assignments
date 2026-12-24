# Question 4:
# Write a program which accepts one number
# and prints cube of that number.
#
# Input  : 5
# Output : 125

def Cube(no):
    return no * no * no

def main():
    No = int(input("Enter the Number : "))

    Ret = Cube(No)
    print("The Cube of Number",No,"is",Ret)


if __name__ == "__main__":
    main()