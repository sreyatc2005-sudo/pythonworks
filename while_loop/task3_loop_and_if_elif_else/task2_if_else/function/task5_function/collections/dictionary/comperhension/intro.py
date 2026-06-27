"""
comperhension:
is easy way to create a new list (list,tuple,set,dictionary) from sequence
syntax:
result = [return_value ,iteration, condition]
"""

numbers = [2,4,6,8,10]
square = [num**2 for num in numbers]
print(square)
cube = [num**3 for num in numbers]
print(cube)
add = [num+2 for num in numbers]
print(add)
