def Addition(no1,no2):
    result = 0
    result = no1 + no2
    return result

def Substraction(no1,no2):
    result = 0
    result = no1 - no2
    return result

def Multiplication(no1,no2):
    result = 0
    result = no1 * no2
    return result

def Division(no1,no2):
    result = 0
    result = no1 / no2
    return result
    

def main():
    ivalue1 = int(input("Enter first number : "))
    ivalue2 = int(input("Enter second number : "))

    ans = Addition(ivalue1, ivalue2)
    print("Addition is : ",ans)    

    ans = Substraction(ivalue1, ivalue2)
    print("Substraction is : ",ans)

    ans = Multiplication(ivalue1, ivalue2)
    print("Multiplication is : ",ans)

    ans = Division(ivalue1, ivalue2)
    print("Division is : ",ans)


if __name__ == "__main__":
    main()
