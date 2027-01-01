# Write a program which accepts one number
# from user and returns its factorial.
#
# Input  : 5
# Output : 120

def fact(no):
    Ret = 1
    for i in range(1,no+1):
        Ret = Ret * i
    return Ret

def main():
    no = int(input("Enter Number :"))
    Ans = fact(no)
    print(Ans)

if __name__ == "__main__":
    main()