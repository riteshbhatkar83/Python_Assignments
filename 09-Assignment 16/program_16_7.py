# Write a program which contains one function that accepts
# one number from user and returns True if number is
# divisible by 5 otherwise returns False.
#
# Input  : 8
# Output : False
#
# Input  : 25
# Output : True

def ChkDivi(no):
    if no % 5 == 0:
        return True
    else:
        return False

def main():
    no = int(input("Enter the number : "))

    Ret = ChkDivi(no)
    print(Ret)

if __name__ == "__main__":
    main()