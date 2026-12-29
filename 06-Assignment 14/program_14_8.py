# 8. Write a lambda function which accepts two numbers
#    and returns addition.

Addition = lambda no1,no2 : no1 + no2

def main():
    No1= int(input("Enter the Number : "))
    No2 = int(input("Enter the Number : "))
    print(f"Addition is {Addition(No1 ,No2)}")

if __name__ == "__main__":
    main()

