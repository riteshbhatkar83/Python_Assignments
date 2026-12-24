# 5. Write a program which accepts one number and
#    prints all odd numbers till that number.
#
# Input  : 10
# Output : 1 3 5 7 9

def OddNums(No):
    for i in range(1,No+1):
        if(i % 2 == 1):
            print(i,end=" ")
        
def main():
    No = int(input("Enter Your Number :"))

    OddNums(No)

if __name__ == "__main__":
    main()