def Factorial(no):
    sum = 1

    for i in range(1,no + 1):
        sum = sum * i

    return sum

def main():
    value = int(input("Enter value : "))

    result = Factorial(value)

    print("Factorial is : ",result)

if __name__ == "__main__":
    main()