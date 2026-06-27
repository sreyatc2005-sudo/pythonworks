num = int(input("Enter limit: "))

i = 1
count = 0

while (i <= num):
    if i % 2 != 0:
        count += 1
    i += 1

print("Total odd numbers =", count)