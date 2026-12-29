ChkEven = lambda no : (no % 2 == 0)

def main():
    value =int(input("Enter number : "))

    result = 0
    result = ChkEven(value)

    if(result):
        print("Number is even")
    else:
        print("Number is odd")

if __name__ == "__main__":
    main()