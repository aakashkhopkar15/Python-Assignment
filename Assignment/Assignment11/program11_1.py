def ChkPrime(no):
    bflag = False

    for i in range(2,no,1):
        if(no % i == 0):        
            return bflag        

    bflag = True

    return bflag

def main():
    value = int(input("Enter the number : "))

    result = ChkPrime(value)

    if(result == True):
        print("It is Prime number")
    else:
        print("It is not Prime number")

if __name__ == "__main__":
    main()
