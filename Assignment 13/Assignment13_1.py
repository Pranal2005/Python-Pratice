# Question 1 : Write a program which accepts length
# and width of rectangle and prints area.

def AreaRectangle(length, width):
    area = length * width
    return area

def main():
    length = float(input("Enter length : "))
    width = float(input("Enter width : "))
    ret = AreaRectangle(length, width)
    print("Area of rectangle is :", ret)

if __name__ == "__main__":
    main()