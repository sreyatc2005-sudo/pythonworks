basic_salary =  25000
hra = basic_salary*20/100
bonus = 5000
gross_salary = basic_salary+hra+bonus
tax = gross_salary*10/100
hand_salary = gross_salary-tax
print("final in hand salary=",hand_salary)