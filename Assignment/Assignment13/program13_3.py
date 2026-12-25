def ChkPerfect(no):
    sum = 0
    bflag = False

    for i in range(1,(no//2) + 1):
        if(no % i == 0):
            sum = sum + i
    if(sum == no):
        bflag = True
            
    return bflag

def main():
    value = int(input("Enter number : "))

    result = 0

    result = ChkPerfect(value)
    if(result == True):
        print("Perfect Number")
    else:
        print("Not a perfect number")

if __name__ == "__main__":
    main()