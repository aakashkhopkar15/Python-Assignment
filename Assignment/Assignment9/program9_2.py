def ChkGreater(no1, no2):
    bflag = False

    if(no1 > no2):
        bflag = True

    return bflag
    
        
def main():
    value1 = int(input("Enter first number : "))
    value2 = int(input("Enter second number : "))

    result = False

    result = ChkGreater(value1, value2)

    if(result == True):
        print("Greater number is : ",value1)

    else:
        print("Greater number is : ",value2)        

if __name__ == "__main__":
    main()