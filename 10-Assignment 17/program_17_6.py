# Write a program which accepts one number from user
# and checks whether that number is prime or not.
#
# Input  : 5
# Output : It is Prime Number

def Prime(no):
    if no <= 1:
        return False

    for i in range(2,no):
        if(no % i == 0):
            return False

    return True


def main():
    no = int(input("Enter number : "))
    Ret  = Prime(no)
    if Ret == True:
        print("It is Prime Number")
    else:
        print("It is Not Prime Number")

if __name__ == "__main__":
    main()