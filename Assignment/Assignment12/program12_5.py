def DisplayReverse(no):

    for i in range(no,0,-1):
        print(i)

def main():
    value = int(input("Enter first element : "))

    if(value < 0):
        print("Invalid number")
    
    DisplayReverse(value)

if __name__ == "__main__":
    main()