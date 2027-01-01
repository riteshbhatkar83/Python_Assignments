# Write a program which accepts number from user
# and returns number of digits in that number.
#
# Input  : 5187934
# Output : 7

def Count(no):
    count = 0
    no = abs(no)

    if no == 0:
        return 1
    
    while no != 0:
        no = no // 10
        count = count+1
    print(count)


def main():
    no = int(input("Enter the Number : "))
    Count(no)


if __name__ == "__main__":
    main()