count_even = lambda nums: len(list(filter(lambda x: x % 2 == 0, nums)))

def main():
    n = int(input("Enter number of elements: "))
    data = [int(input()) for _ in range(n)]

    print("Count of even numbers:", count_even(data))


if __name__ == "__main__":
    main()