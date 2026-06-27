"""
Ask user for units consumed. Calculate bill until user enters 0. Apply simple slab rates (you can define logic).

"""

def calculate_bill(units):
    bill = 0


    # Slab rates
    if units <= 100:
        bill = units * 2
    elif units <= 200:
        bill = (100 * 2) + ((units - 100) * 3)
    else:
        bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)

    return bill
while True:
        units = int(input("Enter units consumed (0 to stop): "))

        if units == 0:
            print("Program stopped.")
            break
amount = calculate_bill(units)
print(f"Electricity Bill = Rs.{amount}")
       

