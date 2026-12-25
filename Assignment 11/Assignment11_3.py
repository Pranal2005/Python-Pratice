# Question 3 : Write a program which accepts one number
# and prints sum of digits.
# Input : 123
# Output : 6

def SumDigits(no):
    sum = 0
    while no != 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10
    return sum

def main():
    value = int(input("Enter number : "))
    ret = SumDigits(value)
    print("Sum of digits is :", ret)

if __name__ == "__main__":
    main()