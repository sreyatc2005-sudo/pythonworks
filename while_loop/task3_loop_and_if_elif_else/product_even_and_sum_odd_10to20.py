product = 1
odd_sum = 0

for i in range(10, 21):
    if i % 2 == 0:
        product *= i
    else:
        odd_sum += i

print("Product of even numbers =", product)
print("Sum of odd numbers =", odd_sum)