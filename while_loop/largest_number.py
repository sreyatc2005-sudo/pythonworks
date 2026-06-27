number = int(input("enter number...."))

large = 0

while(number!=0):

    digit = number%10

    if digit>large:

        large = digit

    number = number//10
print(large)
    