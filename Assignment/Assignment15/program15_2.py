ChkEven = lambda no : no % 2 == 0

def main():
    data = []
    value = int(input("Enter number of elements : "))

    for i in range(value):
        no = int(input())
        data.append(no)

    fdata = list(filter(ChkEven, data))

    print("Updated data : ",fdata)


if __name__ == "__main__":
    main()