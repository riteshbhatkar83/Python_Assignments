# 2. Write a program which accepts radius of
#    circle and prints area of circle.
import math

def Area(Rad):
    return math.pi *Rad * Rad

def main():
    Radius = int(input("Enter radius of Circle :"))

    Ans = Area(Radius)
    print("Area of Circle :",Ans)

if __name__ == "__main__":
    main()