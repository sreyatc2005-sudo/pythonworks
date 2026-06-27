m1 = int(input("Enter mark 1: "))
m2 = int(input("Enter mark 2: "))
m3 = int(input("Enter mark 3: "))

if m1 < 40 or m2 < 40 or m3 < 40:
    print("Fail")
else:
    avg = (m1 + m2 + m3) / 3
    if avg >= 75:
        print("Distinction")
    elif avg >= 60:
        print("First Class")
    else:
        print("Pass")