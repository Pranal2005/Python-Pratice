# Question 2 : Write a program which accepts radius
# of circle and prints area of circle.

def AreaCircle(radius):
    area = 3.14 * radius * radius
    return area

def main():
    value = float(input("Enter radius : "))
    ret = AreaCircle(value)
    print("Area of circle is :", ret)

if __name__ == "__main__":
    main()