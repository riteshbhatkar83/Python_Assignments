# 4. Write a program which accepts one number and
#    prints all even numbers till that number.
#
# Input  : 10
# Output : 2 4 6 8 10

def EvenNums(no):
    for i in range(1,no+1):
        if(i % 2== 0):
            print(i,end=" ")
    


def main():
    No = int(input("Enter your NUmber :"))

    EvenNums(No)

if __name__ == "__main__" :
    main()