num1 = int(input("enter number1:"))
num2 = int(input("enter number2:"))
sd = num1 if num1<num2 else num2
gcd = 1
for num in range(1,sd+1):
    if num1%num==0 and num2%num==0:
        gcd=num
print(gcd)
