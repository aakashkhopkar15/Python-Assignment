def ChkVowel(no):
    bflag = False
    if((no == 'a') or (no == 'e') or (no == 'i') or  (no == 'o') or (no == 'u')):
        bflag = True

    return bflag

def main():
    value = input("Enter character  :")

    result = ChkVowel(value)

    if(result == True):
        print("It is vowel")
    else:
        print("It is consonant")

if __name__ == "__main__":
    main()
