def Square(no1):
    result = 0
    result = no1 * no1

    print("Square of the number is : ",result)


def main():
    value = int(input("Enter the value : "))

    Square(value)

if __name__ == "__main__":
    main()