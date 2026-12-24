def DisplayTable(no):
    for i in range(1, 11):
        print(no * i, end = " ")
    print()

def main():
    value = int(input("Enter number : "))
    DisplayTable(value)

if __name__ == "__main__":
    main()