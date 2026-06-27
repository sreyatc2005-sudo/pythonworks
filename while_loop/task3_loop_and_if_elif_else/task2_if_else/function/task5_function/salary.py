"""
  Write a function to calculate employee salary including bonus and deductions.

"""

def calculate_salary(basic_salary, bonus, deductions):
    total_salary = basic_salary + bonus - deductions
    return total_salary

basic = int(input("Enter basic salary: "))
bonus = int(input("Enter bonus amount: "))
deductions = int(input("Enter deductions: "))

salary = calculate_salary(basic, bonus, deductions)

print("total Salary =", salary)