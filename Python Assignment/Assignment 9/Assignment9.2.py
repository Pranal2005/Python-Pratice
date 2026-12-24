
def ChkGreater(No1, No2):
    if(No1 > No2):
        print(No1,"is greater")
    else:
        print(No2,"is grater")
    

def main():

    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    ChkGreater(A,B)


if __name__ == "__main__":
    main()

