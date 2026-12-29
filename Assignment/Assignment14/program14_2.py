Cube = lambda no : no ** 3

def main():
    value = int(input("Enter the number : "))

    result = 0

    result = Cube(value)
    print("Square is : ",result)
    

if __name__ == "__main__":
    main()