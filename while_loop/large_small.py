number = 123

large = 0

small  =  number%10

while(number!=0):

    digit = number%10

    if digit>large:

        large = digit

    elif digit<small:

        small = digit

    number = number//10

print("largest number=",large)

print("smallest number=",small)
    