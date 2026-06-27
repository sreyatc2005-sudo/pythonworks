num = int(input("Enter a number: "))

largest = 0
second = 0

while num > 0:
    digit = num % 10

    if digit > largest:
        second = largest
        largest = digit
    elif digit > second and digit != largest:
        second = digit

    num = num // 10

print("Second largest digit is:", second)