def Area(radius, pi = 3.14):
    area = 0

    area = radius * radius * pi

    return area

def main():
    value1 = int(input("Enter radius : "))

    result = 0

    result = Area(value1)
    print("Area of circle is : ",result)

if __name__ == "__main__":
    main()