# Write a program which accepts N numbers from user
# and stores them into List.
# Return Minimum number from that List.
#
# Input : Number of elements : 4
# Input Elements : 13 5 45 7
# Output : 5

def Min(Data):
    MinNum = Data[0]
    for no in Data:
        if no < MinNum:
            MinNum = no

    return MinNum

def main():
    no = int(input("Enter numbers of elements :"))
    Data = []

    for i in range(no):
        No = int(input("Enter Number"))
        Data.append(No)

    Ret = Min(Data)
    print(Ret)


if __name__ == "__main__":
    main()