# 5. Write a lambda function which accepts one number
#    and returns True if number is even otherwise False.


EvenNum = lambda no:no % 2 == 0

def main():
    No1 = int(input(" Enter Num : "))
    Ans = EvenNum(No1)
    print(Ans)

if __name__ == "__main__":
    main()