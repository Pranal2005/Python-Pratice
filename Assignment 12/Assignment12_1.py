# Question 1 : Write a program which accepts one character
# and checks whether it is vowel or consonant.
# Input : a
# Output : Vowel

def CheckVowel(ch):
    if ch in "aeiouAEIOU":
        return True
    else:
        return False

def main():
    value = input("Enter character : ")
    ret = CheckVowel(value)
    if ret == True:
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()