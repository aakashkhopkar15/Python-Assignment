def ChkPalindrome(no):
    bflag = False

    if(no < 0):
        bflag = False
        return bflag

    temp = no
    revnumber = 0

    while(no != 0):
        digit = no % 10
        revnumber = (revnumber * 10) + digit
        no = no // 10

    return revnumber == temp



def main():
    value = int(input("Enter number : "))

    result = ChkPalindrome(value)

    if(result == True):
        print("Data is pallindrome")
    else:
        print("Element is not pallindrome")
    

if __name__ == "__main__":
    main()