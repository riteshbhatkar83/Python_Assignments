# Write a program which accepts N numbers from user
# and stores them into List.
# Return addition of all prime numbers from that List.
#
# Main Python file accepts N numbers from user and
# passes each number to ChkPrime() function which is
# part of user-defined module named MarvellousNum.
#
# Name of the function from main Python file
# should be ListPrime().
#
# Input : Number of elements : 6
# Input Elements : 10 7 3 12 11 8
# Output : 21

import MarvellousNum

def ListPrime(Data):
    PData = []
    for no in Data:
        if MarvellousNum.ChkPrime(no)==True:
            PData.append(no)
        
    return PData

def Addition(PData):
    Sum = 0
    for no in PData:
        Sum = no + Sum
    return Sum


def main():
    no = int(input("Enter numbers of elements :"))   
    Data = []

    for i in range(no):
        No = int(input("Enter Number->"))
        Data.append(No)

    A = ListPrime(Data)
    B =Addition(A)
    print(B)
    




    


if __name__ == "__main__":
    main()