# 4. Write a lambda function which accepts two numbers
#    and returns minimum number.

MinNum = lambda no1,no2:no1 if no1<no2 else no2

def main():
    No1 = int(input("Enter the number : "))
    No2 = int(input("Enter the number : "))
    Ans = MinNum(No1 ,No2)
    print(Ans)

if __name__ == "__main__":
    main()