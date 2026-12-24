def Cube(no1):
    result = 0.0
    result = no1 * no1 * no1

    print("Cube of the number is : ",result)


def main():
    value = float(input("Enter the value : "))

    Cube(value)

if __name__ == "__main__":
    main()