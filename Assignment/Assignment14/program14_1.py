Square = lambda no : no ** 2

def main():
    value = int(input("Enter the number : "))

    result = 0

    result = Square(value)
    print("Square is : ",result)
    

if __name__ == "__main__":
    main()
