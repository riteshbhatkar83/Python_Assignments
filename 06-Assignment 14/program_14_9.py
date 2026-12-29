# 9. Write a lambda function which accepts two numbers
#    and returns multiplication.

MultNum = lambda no1 ,no2 : no1 * no2

def main():
    No1 = int(input("Enter Number : "))
    No2 = int(input("Enter Number : "))
    print(f"multiplication->{MultNum(No1,No2)}")

if __name__ == "__main__":
    main()