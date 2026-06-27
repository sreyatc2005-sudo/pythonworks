salary = int(input("Enter salary: "))

if salary < 20000:
    bonus = salary * 0.20
elif salary <= 50000:
    bonus = salary * 0.10
else:
    bonus = salary * 0.05

total = salary + bonus
print("Bonus =", bonus)
print("Total Salary =", total)