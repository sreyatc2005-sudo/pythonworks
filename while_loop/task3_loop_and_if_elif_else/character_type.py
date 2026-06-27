ch = input("Enter a character: ")

if ch.isalpha():
    if ch.isupper():
        print("Uppercase Alphabet")
    else:
        print("Lowercase Alphabet")
elif ch.isdigit():
    print("Number")
else:
    print("Special Character")