total_bill = 0

while True:
    price = input("Enter item price: ")

    if price == "done":
        break

    total_bill = total_bill + float(price)

print("Total Bill =", total_bill)