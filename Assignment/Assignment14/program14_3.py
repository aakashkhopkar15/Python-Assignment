Maximum = lambda no1, no2 : no1 > no2

def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    result = 0

    result = Maximum(value1, value2)

    if(result):
        print("Maximum number is : ",value1)
    else:
        print("Maximum number is : ",value2)

if __name__ == "__main__":
    main()