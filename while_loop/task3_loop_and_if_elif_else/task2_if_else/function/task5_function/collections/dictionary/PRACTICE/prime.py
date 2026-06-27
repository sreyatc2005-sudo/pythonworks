nums = int(input("enter number:"))
is_prime = True
for num in range(2,nums):
    if nums%num==0:
        is_prime=False
        break
print(is_prime)
