# Write a program which accepts one number
# and displays below pattern.
#
# Input : 5
#
# Output :
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5
# 1 2 3 4 5

def Pattern(no):
    for i in range(no):
        for j in range(1,no+1):
            print(j,end=" ")
        print()

def main():
    no = int(input("Enter the Number : "))
    Pattern(no)


if __name__ == "__main__":
    main()