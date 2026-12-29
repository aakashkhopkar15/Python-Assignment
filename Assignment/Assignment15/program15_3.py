ChkOdd= lambda no : no % 2 == 1

def main():
    data = []
    value = int(input("Enter number of elements :"))

    for i in range(value):
        no = int(input())
        data.append(no)

    fdata= list(filter(ChkOdd, data))

    print("Updated data : ",fdata)

if __name__ == "__main__":
    main()