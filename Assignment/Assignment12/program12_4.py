def Display(no):

    for i in range(1,no+1):
        print(i)

def main():
    value = int(input("Enter first element : "))

    if(value < 0):
        print("Invalid number")
    
    Display(value)

if __name__ == "__main__":
    main()