ChkDivisible = lambda no : (no % 5 == 0)

def main():
    value =int(input("Enter number : "))

    result = 0
    result = ChkDivisible(value)

    if(result):
        print("Number is Divisible by 5")
    else:
        print("Number is not Divisible by 5")

if __name__ == "__main__":
    main()