# Write a program which accepts name from user
# and displays length of its name.
#
# Input  : Marvellous
# Output : 10

def lengthX(str):
    return len(str)

def main():
    str = input("Enter string : ")
    Ret = lengthX(str)
    print(Ret)

if __name__ == "__main__":
    main()