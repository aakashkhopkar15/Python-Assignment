def Reverse(no):

    if(no == 0):
        return 0

    if(no < 0):
        no = - no

    sum = 0
    digit = 0

    while(no != 0):
        digit = no % 10
        sum = (sum * 10) + digit
        no = no // 10

    return sum

def main():
    value = int(input("Enter number : "))
    result = 0

    result = Reverse(value)

    print("Reverse number is : ",result)
    

if __name__ == "__main__":
    main()