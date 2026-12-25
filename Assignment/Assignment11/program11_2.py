def ChkCount(no):
    icount = 0
    digit = 0

    if(no == 0):
        return 1

    if(no < 0):
        no = - no

    while(no != 0):
        icount = icount + 1
        digit = digit % 10
        no = no // 10
     
    return icount

def main():
    value = int(input("Enter number : "))
    result = 0

    result = ChkCount(value)

    print("Count of digits are : ",result)
    

if __name__ == "__main__":
    main()