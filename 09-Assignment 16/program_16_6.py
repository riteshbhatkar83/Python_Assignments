# Write a program which accepts number from user and
# checks whether that number is positive or negative or zero.
#
# Input  : 11
# Output : Positive Number
#
# Input  : -8
# Output : Negative Number
#
# Input  : 0
# Output : Zero

def ChkNum(no):
    if no >= 1:
        print("Positive Number")
    elif no < 1:
        print("negative Number")
    elif no == 0:
        print("zero")
    else:
        print("Not Valid")

def main():
    no = int(input("Enter the num : "))
    ChkNum(no)

if __name__ == "__main__":
    main()