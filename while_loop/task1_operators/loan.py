loan_amount = 50000
interest_rate = 10
time = 2

interest = (loan_amount * interest_rate * time) / 100
total_amount = loan_amount + interest

monthly_payment = total_amount / (time * 12)

print("Total Interest =", interest)
print("Total Amount =", total_amount)
print("Approximate Monthly Payment =", monthly_payment)