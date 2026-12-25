# 1. Write a program which accepts one character
#    and checks whether it is vowel or consonant.
#
# Input  : a
# Output : Vowel

def ChkVowel(str):
    for ch in "aeiouAEIOU":
        if(ch == str):
            return True

    return False

        

def main():
    ch = input("Enter your charcter :")

    if (len(ch) != 1) or (ch not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        return

    Ret = ChkVowel(ch)
    if(Ret == True):
        print("Vowel")
    else:
        print("Not Vowel")

if __name__ == "__main__":
    main()