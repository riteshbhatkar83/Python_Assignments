# 7. Write a lambda function which accepts one number
#    and returns True if divisible by 5.

DivFive = lambda no:no % 5 == 0

def main():
    No = int(input("Enter The Number : "))
    Ans = DivFive(No)
    print(Ans)

if __name__ == "__main__":
    main()