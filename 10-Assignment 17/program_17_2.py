# Write a program which accepts one number
# and displays below pattern.
#
# Input : 5
#
# Output :
# * * * * *
# * * * * *
# * * * * *
# * * * * *
# * * * * *

def Pattern(no):
    for i in range(no):
        for j in range(no):
            print("*",end=" ") 
        print()

def main():
    no = int(input("Enter Number : "))

    Pattern(no)

if __name__ == "__main__":
    main()