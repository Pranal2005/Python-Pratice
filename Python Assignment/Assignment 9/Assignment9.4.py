def Cube(No):
        return No*No*No

def main():

    A = int(input("Enter number: "))
    
    Ret = Cube(A)
    print("Cube is : ",Ret)


if __name__ == "__main__":
    main()

