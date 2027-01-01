# Write a program which accepts N numbers from user
# and stores them into List.
# Return addition of all elements from that List.
#
# Input : Number of elements : 6
# Input Elements : 13 5 45 7 4 56
# Output : 130

def Addition(Data):
    Sum = 0
    for no in Data:
        Sum = no + Sum
    print(Sum)

def main():
    no = int(input("Enter number of elements : "))
    Data = []

    for i in range(no):
        Num = int(input("Enter Number :"))
        Data.append(Num)

    Addition(Data)



if __name__ == "__main__":
    main()