def Sum(no):
    sum = 0

    for i in range(6):
        sum = sum + i

    return sum

def main():
    value = int(input("Enter value : "))

    result = Sum(value)

    print("Sum of first N number is : ",result)

if __name__ == "__main__":
    main()