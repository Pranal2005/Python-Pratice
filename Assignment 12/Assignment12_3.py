# Question 3 : Write a program which accepts two numbers
# and prints addition, subtraction, multiplication
# and division.

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    print("Addition is :", no1 + no2)
    print("Subtraction is :", no1 - no2)
    print("Multiplication is :", no1 * no2)
    print("Division is :", no1 / no2)

if __name__ == "__main__":
    main()