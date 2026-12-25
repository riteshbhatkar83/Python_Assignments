# 3. Write a program which accepts one number
#    and prints sum of digits.
#
# Input  : 123
# Output : 6

def SumDigit(no):
    Sum = 0
    Digit = 0
    No = abs(No)
    while(no != 0):
        Digit = no % 10
        Sum = Sum + Digit
        no = no // 10

    return Sum

def main():
    No = int(input("Enter the Number : "))

    Ret = SumDigit(No)
    print("sum of digits : ",Ret)

if __name__ == "__main__":
    main()