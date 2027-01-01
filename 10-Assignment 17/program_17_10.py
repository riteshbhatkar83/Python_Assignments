# Write a program which accepts number from user
# and returns addition of digits in that number.
#
# Input  : 5187934
# Output : 37

def DigitAdd(no):
    iSum = 0
    iDigit = 0
    no = abs(no)

    while(no != 0):
        iDigit = no % 10
        iSum = iSum + iDigit
        no = no // 10

    print(iSum)


def main():
    no = int(input("Enter the Number : "))
    DigitAdd(no)


if __name__ == "__main__":
    main()