# Write a program which accepts one number
# and displays below pattern.
#
# Input : 5
#
# Output :
# * * * * *
# * * * *
# * * *
# * *
# *

def Pattern(no):
    no2 = no
    for i in range(no):
        for j in range(no2):
            print("*",end=" ")
        no2 = no2 - 1
        print()

def main():
    no = int(input("Enter the Number : "))
    Pattern(no)


if __name__ == "__main__":
    main()