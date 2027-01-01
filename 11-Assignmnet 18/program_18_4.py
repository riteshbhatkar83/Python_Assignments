# Write a program which accepts N numbers from user
# and stores them into List.
# Accept another number from user and return
# frequency of that number from List.
#
# Input : Number of elements : 11
# Input Elements : 13 5 45 7 4 56 5 34 2 5 65
# Element to search : 5
# Output : 3

def Min(Data,FNum):
    count = 0
    for no in Data:
        if no == FNum:
            count = count +1

    return count

def main():
    no = int(input("Enter numbers of elements :"))
    
    Data = []

    for i in range(no):
        No = int(input("Enter Number->"))
        Data.append(No)

    FNum = int(input("Enter number which freq want :"))

    Ret = Min(Data,FNum)
    print(Ret)


if __name__ == "__main__":
    main()