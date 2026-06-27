number = 123
sum = 0
while(number!=0):
    last_digit = number%10
    squre = last_digit**2
    sum = sum+squre
    number = number//10
print(sum)