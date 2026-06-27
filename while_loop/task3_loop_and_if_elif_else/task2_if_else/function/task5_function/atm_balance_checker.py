balance = 5000
def deposite(amount):
    global balance
    balance = balance+amount
    print("deposited",amount)
def withdraw(amount):
    global balance
    if balance>=amount:
        balance = balance - amount
        print("withdrawal",amount)
    else:
        print("insufficient balance")
def balance_checker():
    print("current balance=",balance)

deposite(1000)
withdraw(2000)
balance_checker()