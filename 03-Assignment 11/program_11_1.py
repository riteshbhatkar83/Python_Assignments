# 1. Write a program which accepts one number
#    and checks whether it is prime or not.
#
# Input  : 11
# Output : Prime Number

def ChkPrime(no):
    if No <= 1:
        return True
    
    for i in range(2,no):
        if(no % i == 0):
            return True
    return False

def main():
    No = int(input("Enter Your Number :"))

    Ret = ChkPrime(No)

    if(Ret == True):
        print("Not Prime")
    else:
        print(" Prime")
        

if __name__ == "__main__" :
    main()
