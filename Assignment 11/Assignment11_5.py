# Question 5 : Write a program which accepts one number
# and checks whether it is palindrome or not.
# Input : 121
# Output : Palindrome

def CheckPalindrome(no):
    temp = no
    rev = 0
    while no != 0:
        digit = no % 10
        rev = (rev * 10) + digit
        no = no // 10
    if rev == temp:
        return True
    else:
        return False

def main():
    value = int(input("Enter number : "))
    ret = CheckPalindrome(value)
    if ret == True:
        print("Palindrome")
    else:
        print("Not Palindrome")

if __name__ == "__main__":
    main()