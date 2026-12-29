# 10. Write a lambda function using filter() which accepts
#     a list of numbers and returns the count of even
#     numbers.

def main():
    Data = [1,2,3,4,5,5]
    FData = []
    FData = list(filter(lambda no : no % 2 == 0, Data))
    print("Count of even numbers :",len(FData))

if __name__ == "__main__":
    main()