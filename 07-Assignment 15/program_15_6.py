# 6. Write a lambda function using reduce() which accepts
#    a list of numbers and returns the minimum element.
from functools import reduce

MinNum = lambda no1,no2 : no1 if no1<no2 else no2

def main():
    Data = [1,2,3,4,5,6]
    RData = 0
    RData = reduce(MinNum,Data)
    print(RData)

if __name__ == "__main__":
    main()