ChkEven = lambda no : (no % 2 == 0)

def main():
    value =int(input("Enter number : "))

    result = 0
    result = ChkEven(value)

    if(result):
        print("Number is odd")
    else:
        print("Number is even")

if __name__ == "__main__":
    main()