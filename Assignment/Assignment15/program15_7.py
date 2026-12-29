ChkLength = lambda value : len(value) > 5

def main():
    data = []
    count = int(input("Enter number of elements :"))

    for i in range(count):
        no = input()
        data.append(no)
        
    fdata = list(filter(ChkLength, data))

    print(fdata)

if __name__ == "__main__":
    main()