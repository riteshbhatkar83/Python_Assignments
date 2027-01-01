# Write a program which accepts N numbers from user
# and stores them into List.
# Return Maximum number from that List.
#
# Input : Number of elements : 7
# Input Elements : 13 5 45 7 4 56 34
# Output : 56

def Max(Data):
    MaxNum = Data[0]
    for no in Data:
        if no > MaxNum:
            MaxNum = no

    return MaxNum

def main():
    no = int(input("Enter numbers of elements :"))
    Data = []

    for i in range(no):
        No = int(input("Enter Number"))
        Data.append(No)

    Ret = Max(Data)
    print(Ret)


if __name__ == "__main__":
    main()