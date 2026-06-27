num = int(input("Enter a number: "))

if 1 <= num <= 50:
    print("Low")
elif 51 <= num <= 100:
    print("Medium")
elif num > 100:
    print("High")
else:
    print("Invalid input")