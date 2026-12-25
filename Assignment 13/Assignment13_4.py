# Question 4 : Write a program which accepts one number
# and prints binary equivalent.
# Input : 10
# Output : 1010

def Binary(no):
    rev = 0
    place = 1
    while no != 0:
        digit = no % 2
        rev = rev + (digit * place)
        place = place * 10
        no = no // 2
    return rev

def main():
    value = int(input("Enter number : "))
    ret = Binary(value)
    print("Binary equivalent is :", ret)

if __name__ == "__main__":
    main()