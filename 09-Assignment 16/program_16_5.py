# Write a program which displays 10 to 1 on screen.
#
# Output : 10 9 8 7 6 5 4 3 2 1

def Diaplay(no):
    for i in range(10,0,-1):
        print(i,end=" ")

def main():
    Diaplay(10)

if __name__ == "__main__":
    main()