calories = [1200,1500,1700,1800,1900,2100,1900,2000]
#display all cosumed calories
for cal in calories:
    print(cal)
print(" ")
#cal>1500
for cal in calories:
    if cal>=1500:
        print(cal)
print(" ")
#cal<1600
for cal in calories:
    if cal<=1600:
        print(cal)
print(" ")
#btw 1500 and 2000
for cal in calories:
    if cal>=1500 and cal<=2000:
        print(cal)
print(" ")
#total
total = sum(calories)
print("total  calories=",total)
#avg
avg = total/len(calories)
print("avg calories=",avg)
#list methods






