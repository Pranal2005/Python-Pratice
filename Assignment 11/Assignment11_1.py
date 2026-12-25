# Question 1 : Write a program which accepts one number
# and checks whether it is prime or not.
# Input : 11
# Output : Prime Number

def CheckPrime(no):
    if no <= 1:
        return False
    for i in range(2, no):
        if no % i == 0:
            return False
    return True

def main():
    value = int(input("Enter number : "))
    ret = CheckPrime(value)
    if ret == True:
        print("Prime Number")
    else:
        print("Not Prime Number")

if __name__ == "__main__":
    main()