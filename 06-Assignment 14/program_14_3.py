# 3. Write a lambda function which accepts two numbers
#    and returns maximum number.

MaxNum = lambda no1,no2:no1 if no1>no2 else no2

def main():
    No1 = int(input("Enter 1st No :"))
    No2 = int(input("Enter 2st No :"))
    Ans = MaxNum(No1,No2)
    print("Maximum number is :",Ans)
    

if __name__ == "__main__" :
    main()