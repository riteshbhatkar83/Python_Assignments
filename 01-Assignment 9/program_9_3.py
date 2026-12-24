# Question 3:
# Write a program which accepts one number
# and prints square of that number.
#
# Input  : 5
# Output : 25

def square(no):
    iRet = 0
    iRet = no * no

    print("square of number",no,"is",iRet)

def main():
    No = int(input("enter number : "))

    square(No)

if __name__ == "__main__":
    main()