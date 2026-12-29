# 5. Write a lambda function which accepts one number
#    and returns True if number is odd otherwise False.


OddNum = lambda no : no % 2 == 1

def main():
    No1 = int(input(" Enter Num : "))
    Ans = OddNum(No1)
    print(Ans)

if __name__ == "__main__":
    main()