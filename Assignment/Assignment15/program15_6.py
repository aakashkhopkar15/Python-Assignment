from functools import reduce

Minimum = lambda no1, no2 : no1 if no1 < no2 else no2

def main():
    data = []
    count = int(input("Enter number of elements :"))

    for i in range(count):
        no = int(input())
        data.append(no)

    rdata = reduce(Minimum, data)

    print("Minimum value : ",rdata)

if __name__ == "__main__":
    main()