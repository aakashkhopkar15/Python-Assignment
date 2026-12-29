from functools import reduce

Addition = lambda no1, no2 : no1 + no2

def main():
    data = []
    count = int(input("Enter number of elements :"))

    for i in range(count):
        no = int(input())
        data.append(no)

    rdata = reduce(Addition, data)

    print("Updated data : ",rdata)

if __name__ == "__main__":
    main()