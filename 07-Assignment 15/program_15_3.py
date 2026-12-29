# 3. Write a lambda function using filter() which accepts
#    a list of numbers and returns a list of odd numbers.

OddNum = lambda no : no % 2 == 1

def main():
    Data = [1,2,3,4,5,5,6]
    FData = []
    FData = list(filter(OddNum, Data))

if __name__ =="__main__":
    main()