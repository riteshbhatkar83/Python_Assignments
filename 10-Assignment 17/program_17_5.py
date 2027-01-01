# Write a program which accepts one number from user
# and returns addition of its factors.
#
# Input  : 12
# Output : 16 (1+2+3+4+6)

def factAdd(no):
    Ans = 0
    for i in range(1,no,1):
        if(no % i == 0):
            Ans = Ans + i
    return Ans

def main():
    no = int(input("Enter Number : "))

    Ret = factAdd(no)
    print(Ret)

if __name__ == "__main__":
    main()