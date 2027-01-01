# Write a program which accepts number from user
# and prints that number of "*" on screen.
#
# Input  : 5
# Output : * * * * *

def Display(no):
    for i in range(no):
        print("*",end=" ")

def main():
    no = int(input("Enter the number : "))
    Display(no)

if __name__ == "__main__":
    main()