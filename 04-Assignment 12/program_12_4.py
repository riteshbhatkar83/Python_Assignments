# 4. Write a program which accepts one number
# 4. Write a program which accepts one number
#    and prints that many numbers starting from 1.
#
# Input  : 5
# Output : 1 2 3 4 5

def Display(no):
    for i in range(1,no+1):
        print(i,end=" ")

def main():
    No = int(input("Enter Number :"))

    Display(No)

if __name__ == "__main__":
    main()