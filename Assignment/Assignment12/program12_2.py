def PrintFactor(no):
    for i in range(1,no+1):
        if(no % i == 0):
            print(i)

def main():
    value = int(input("Enter data  :"))

    PrintFactor(value)        

if __name__ == "__main__":
    main()