balance = 10000

while(True):

    amount = int(input("Enter withdrawal amount...."))

    if amount>balance:
        
        print("Insufficient Balance")
        break
    balance = balance - amount

    print("your available balanceis =", balance)