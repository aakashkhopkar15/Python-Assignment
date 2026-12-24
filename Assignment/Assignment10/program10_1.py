def Table(no):
    icnt = 1

    while(icnt <= 10):
        print(no * icnt)
        icnt = icnt + 1

def main():
    value = int(input("Enter value : "))

    Table(value)

if __name__ == "__main__":
    main()
