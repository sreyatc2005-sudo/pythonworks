"""
lamda func:- anonymous func with single expression

"""

cube =lambda  n:n**3
print(cube(3))

add =lambda num1,num2:num1+num2
print(add(100,200))

sub =lambda num1,num2:num1-num2
print(sub(100,80))

odd_or_even =lambda num:"even" if num%2==0 else "odd"
print(odd_or_even(10))

squre =lambda n:n**2
print(squre(3))

large =lambda num1,num2:num1 if num1>num2 else num2
print(large(1,2))

small =lambda n1,n2:n1 if n1<n2 else n2
print(small(100,200))