# Write a program which contains one function named as Add()
# which accepts two numbers from user and returns
# addition of that two numbers.
#
# Input  : 11 5
# Output : 16
def AddNum(No1 ,No2):
    return No1 + No2

def main():
    No1 = int(input("Enter the Number : "))
    No2 = int(input("Enter the Number : "))

    Ret = AddNum(No1,No2)
    print(Ret)

if __name__ == "__main__":
    main()