def Display(name, age):
    print("Hello", name, ", you will turn", age + 1, "next year.")

def main():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    Display(name, age)

if __name__ == "__main__":
    main()