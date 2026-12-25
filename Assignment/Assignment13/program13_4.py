def DisplayBinary(No):

    Binary = bin(No)[2:]
    print("Binary equivalent :", Binary)

def main():

    Value = int (input ("Enter number : "))

    DisplayBinary(Value)


if __name__ == "__main__":
    main()