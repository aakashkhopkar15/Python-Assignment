ChkDivisible = lambda value : value % 3 == 0 and value % 5 == 0

def main():
    data = []
    count = int(input("Enter number of elements :"))

    for i in range(count):
        no = int(input())
        data.append(no)
        
    fdata = list(filter(ChkDivisible, data))

    print(fdata) 

if __name__ == "__main__":
    main()