# Question 3 : Write a program which accepts one number
# and checks whether it is perfect number or not.
# Input : 6
# Output : Perfect Number

def CheckPerfect(no):
    sum = 0
    for i in range(1, no):
        if no % i == 0:
            sum = sum + i
    if sum == no:
        return True
    else:
        return False

def main():
    value = int(input("Enter number : "))
    ret = CheckPerfect(value)
    if ret == True:
        print("Perfect Number")
    else:
        print("Not Perfect Number")

if __name__ == "__main__":
    main()