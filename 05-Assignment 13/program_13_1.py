# 1. Write a program which accepts length and
#    width of rectangle and prints area.

def Area(no1,no2):
    return no1 * no2

def main():
    length = int(input("Enter length : "))
    width  = int(input("Enter width : "))

    Ans = Area(length,width)
    print("Area of rectangle",Ans)

if __name__ == "__main__":
    main()