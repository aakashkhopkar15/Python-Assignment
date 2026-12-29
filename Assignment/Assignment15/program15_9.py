from functools import reduce

Product = lambda no1, no2 : no1 * no2 

def main():
    data = []
    count = int(input("Enter number of elements :"))

    for i in range(count):
        no = int(input())
        data.append(no)
        
    rdate = reduce(Product, data)

    print("Product of all element : ",rdate) 

if __name__ == "__main__":
    main()