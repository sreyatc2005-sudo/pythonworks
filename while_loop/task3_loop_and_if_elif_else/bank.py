age = int(input("Enter age: "))
amount = int(input("Enter deposit amount: "))

if age < 18:
    rate = 0.04
elif age <= 60:
    rate = 0.06
else:
    rate = 0.08

interest = amount * rate
print("Interest =", interest)