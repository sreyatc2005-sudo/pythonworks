even_count = 0
odd_count = 0

limit = int(input("enter limit...."))

for num in range(1,limit+1):
    if num%2==0:
        even_count = even_count+1
    else:
        odd_count = odd_count+1

print("even count=",even_count)

print("odd count=",odd_count)
