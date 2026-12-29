# 5. Write a lambda function using reduce() which accepts
#    a list of numbers and returns the maximum element.

from functools import reduce

MaxNum = lambda no1, no2 : no1 if no1>no2 else no2

def main():
    Data = [1,2,3,4,99,68,7]
    FData = 0
    RData = reduce(MaxNum ,Data)
    print(RData)

if __name__ == "__main__":
    main()