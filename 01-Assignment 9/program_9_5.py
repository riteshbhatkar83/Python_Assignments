# Question 5:
# Write a program which accepts one number and
# checks whether it is divisible by 3 and 5.
#
# Input  : 15
# Output : Divisible by 3 and 5

def Divisible(no):
    if (no % 3 == 0  and no % 5 == 0):
        print("divisable")
    else:
        print("not divisable")

def main():
    No = int(input("Enter the number : "))

    Divisible(No)

if __name__ == "__main__":
    main()