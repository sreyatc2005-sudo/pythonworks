number = 5
product = 1
for num in range(1,11):
    if num%number==0:
        product+=1
    print(num, "x", number, "=", num * number)
