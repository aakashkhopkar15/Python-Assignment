Square= lambda no : no ** 2

def main():
    data = []

    value = int(input("Enter number of elements : "))

    for i in range(value):
        no = int(input())
        data.append(no)

    mdata = list(map(Square,data))

    print("Updated data : ",mdata)

if __name__ == "__main__":
    main()
