# 7. Write a lambda function using filter() which accepts
#    a list of strings and returns a list of strings
#    having length greater than 5.

LargeStr = lambda str : len(str) > 5

def main():
    Data = ["Jethalal","Babita","Aiyer","Daya"]
    Fdata =[]
    Fdata =list(filter(LargeStr,Data))
    print(Fdata)

if __name__ == "__main__":
    main()