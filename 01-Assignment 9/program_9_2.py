# Question 2:
# Write a program which contains one function named as
# ChkGreater() that accepts two numbers and prints
# the greater number.
#
# Input  : 10 20
# Output : 20 is greater

def ChkGreater(iNo1,iNo2):
    if(iNo1 > iNo2):
        print(iNo1, "is greater")
    elif(iNo2 > iNo1):
        print(iNo2, "is greater")
    else:
        print("Both numbers are equal")

def main():
    print("Enter the Numbers :")
    iNo1 = int(input())
    iNo2 = int(input())

    ChkGreater(iNo1 ,iNo2)
    

if __name__ == "__main__":
    main()