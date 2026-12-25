# 4. Write a program which accepts one number
#    and prints binary equivalent.
# Binary equivalent means converting a decimal number (base 10) into a binary number (base 2).

def DecToBinary(iNo):
    iDigit = 0
    iBinary = 0
    iPlace = 1
    while(iNo != 0):
        iDigit = iNo % 2
        iBinary = iBinary + (iDigit * iPlace)
        iPlace = iPlace * 10  # 1->10->100->1000
        iNo = iNo // 2


    print(iBinary)


def main():
    No = int(input("Enter Decimal Number : "))

    DecToBinary(No)


if __name__ == "__main__":
    main()
