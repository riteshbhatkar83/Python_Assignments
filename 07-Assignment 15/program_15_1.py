# 1. Write a lambda function using map() which accepts
#    a list of numbers and returns a list of squares
#    of each number.

def main():
    Data = [2,3,4,5,6]
    Ret = []

    Ret = list(map(lambda no : no**2 ,Data))
    print(Ret)

if __name__ == "__main__":
    main()
