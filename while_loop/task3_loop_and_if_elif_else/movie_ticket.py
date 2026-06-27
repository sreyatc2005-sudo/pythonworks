age = int(input("Enter age: "))
day = input("Enter day (weekday/weekend): ").lower()

if age < 12:
    price = 100
elif age <= 60:
    price = 200
else:
    price = 150

if day == "weekend":
    price += 50

print("Ticket Price =", price)