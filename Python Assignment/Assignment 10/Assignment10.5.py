def DisplayOdd(no):
    for i in range(1, no + 1):
        if i % 2 != 0:
            print(i, end = " ")
    print()

def main():
    value = int(input("Enter number : "))
    DisplayOdd(value)

if __name__ == "__main__":
    main()