num = int(input("enter number:"))
if num%15==0:
    print("fizz-buzz")
elif num%5==0:
    print("buzz")
elif num%3==0:
    print("fizz")
else:
    print("invalid")