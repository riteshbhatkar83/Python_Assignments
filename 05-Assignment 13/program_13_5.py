# 5. Write a program which accepts marks
#    and displays grade.
#
# Condition:
# >= 75 : Distinction
# >= 60 : First Class
# >= 50 : Second Class
# <  50 : Fail

def DisplayGrade(Marks):
    if Marks < 0 or Marks > 100:
        print("Invalid Marks")

    elif Marks >= 75:
        print("Distinction")

    elif Marks >= 60:
        print("First Class")

    elif Marks >= 50:
        print("Second Class")

    else:
        print("Fail")

def main():
    Marks = float(input("Enter the marks : "))

    DisplayGrade(Marks)

if __name__ == "__main__":
    main()