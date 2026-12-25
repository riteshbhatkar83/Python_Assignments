# 4. Write a program which accepts one number
#    and prints reverse of that number.
#
# Input  : 123
# Output : 321

def Reverse(no):
    Digit = 0
    Rev   = 0
    while(no != 0):
        Digit = no % 10 
        Rev = (Rev * 10) + Digit
        no = no // 10

    return Rev

def main():
    No = int(input("Enter Your number :"))

    Ret = Reverse(No)
    print(Ret)

if __name__ == "__main__":
    main()



