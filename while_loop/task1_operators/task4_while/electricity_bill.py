total = 0
while True:
    units = int(input("Enter units consume: "))



    if units == 0:
        print("Program Ended")
        break

    if units <= 100:
        bill = units * 5

    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)

    else:
        bill = (100 * 5) + (100 * 7) + (units - 200) * 10


    print("Electricity Bill for {units} units =", bill)
    total += bill
    print("total bill =",total)