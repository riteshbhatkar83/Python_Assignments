# 9. Write a lambda function using reduce() which accepts
#    a list of numbers and returns the product of
#    all elements.

import functools 

def main():
    Data =[1, 2, 3, 4, 5]
    RData = 0
    RData = functools.reduce(lambda no1 ,no2 : no1 * no2, Data)
    print(RData)

if __name__ == "__main__":
    main()