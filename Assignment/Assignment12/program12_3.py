Addition = lambda no1, no2 : no1 + no2
Subtraction = lambda no1, no2 : no1 - no2
Multiplication = lambda no1, no2 : no1 * no2

def Division(no1, no2):
    if(no2 == 0):
        print("Invalid Division")
        return None
    else:
        return no1 // no2

def main():
    value1 = int(input("Enter first element : "))
    value2 = int(input("Enter second element : "))

    result = 0

    result = Addition(value1, value2)
    print("Addition is : ",result)

    result = Subtraction(value1, value2)
    print("Subtraction is : ",result)

    result = Multiplication(value1, value2)
    print("Multiplication is : ",result)

    result = Division(value1, value2)

    if(result == None):
        print("Second number is zero")
    else:
        print("Division is : ",result)

if __name__ == "__main__":
    main()