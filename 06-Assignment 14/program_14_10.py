# 10. Write a lambda function which accepts three numbers
#     and returns largest number.


LargeNum = lambda no1 ,no2 ,no3 : no1 if no1>no2 and no1>no3 else no2 if no2>no1 and no2>no3 else no3
LargeNum2 = lambda no1,no2,no3 : max(no1,no2,no3)

def main():
    No1 = int(input("Enter Number : "))
    No2 = int(input("Enter Number : "))
    No3 = int(input("Enter Number : "))
    print(f"largest number->{LargeNum(No1,No2,No3)}")
    print(f"largest number->{LargeNum2(No1,No2,No3)}")

if __name__ == "__main__":
    main()