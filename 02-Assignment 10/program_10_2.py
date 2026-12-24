# 2. Write a program which accepts one number and
#    prints sum of first N natural numbers.
#
# Input  : 5
# Output : 15

def SumNatural(no):
    Sum = 0
    for i in range(1,no+1):
        Sum = Sum + i
    return Sum

def main():
    NO = int(input("Enter your Number :"))

    Sumation = SumNatural(NO)
    print("Summation is :",Sumation)

if __name__ == "__main__":
    main()