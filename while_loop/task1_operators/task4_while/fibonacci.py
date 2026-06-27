terms = int(input("Enter number of terms: "))

a = 0
b = 1
count = 1

while count <= terms:
    print(a)

    c = a + b
    a = b
    b = c

    count += 1