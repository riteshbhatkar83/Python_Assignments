# 2. Write a program which accepts one number
#    and prints count of digits in that number.
#
# Input  : 7521
# Output : 4

def CountDigit(iNo):
    iNo = abs(iNo)   #-7521 input दिला, तर तो 7521 होईल.

    if iNo == 0:
        print(1)
        return
    
    iCount = 0
    while(iNo != 0):
        iCount = iCount+1
        iNo = iNo // 10

    print(iCount)


def main():
    No = int(input("Enter your Number : "))

    CountDigit(No)

if __name__ == "__main__" :
    main()