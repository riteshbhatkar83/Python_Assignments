# 8. Write a lambda function using filter() which accepts
#    a list of numbers and returns a list of numbers
#    divisible by both 3 and 5.

def main():
    Data = [10, 15, 20, 30, 45, 50]
    FData=[]
    FData=list(filter(lambda no :no % 3 == 0 and no % 5 == 0 , Data))
    print(FData)

if __name__ == "__main__":
    main()