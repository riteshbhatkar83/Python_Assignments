# 5. Write a program which accepts one number
#    and checks whether it is palindrome or not.
#
# Input  : 121
# Output : Palindrome

def ChkPalandrome(no):
    Digit = 0
    Rev = 0
    original = no

    while(no != 0):
        Digit = no % 10
        Rev = (Rev * 10)+ Digit
        no = no // 10

    if(original == Rev):
        return True

    return False

def main():
    No = int(input("Enter your number : "))

    Result = ChkPalandrome(No)

    if(Result == True):
        print("it is palandrome")
    else:
        print("it is not Palandrome")


if __name__ == "__main__":
    main()