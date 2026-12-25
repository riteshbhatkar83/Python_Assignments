# 3. Write a program which accepts one number
#    and checks whether it is perfect number or not.
#
# Input  : 6
# Output : Perfect Number

# Example 1: Number 6
# Factors of 6 excluding itself: 1, 2, 3
# 1 + 2 + 3 = 6

def IsPerfect(no):
    Sum = 0
    for i in range(1,no):
        if(no % i == 0):
            Sum = Sum + i

    return(Sum == no) and (iNo > 0)


def main():
    No = int(input("Enter Number : "))

    Ans = IsPerfect(No)

    if(Ans == True):
        print("is Perfect")
    else:
        print("not Perfect")

if __name__ == "__main__":
    main()



