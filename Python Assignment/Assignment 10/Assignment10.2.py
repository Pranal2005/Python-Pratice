def SumNatural(no):
    sum = 0
    for i in range(1, no + 1):
        sum = sum + i
    return sum

def main():
    value = int(input("Enter number : "))
    
    ret = SumNatural(value)
    print("Sum is :", ret)

if __name__ == "__main__":
    main()