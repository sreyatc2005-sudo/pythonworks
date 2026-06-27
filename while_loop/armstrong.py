# number = int(input("enter number:"))
# copy = number
# count = 0
# while(number!=0):
#     digit = number%10
#     count +=1
#     number = number//10

# total = 0
# while(copy!=0):
#     digit = copy%10
#     exponent = digit**count
#     total = total+exponent
#     copy = copy//10
# print(total)


number = int(input("enter number:"))
number_copy  = number
count = 0
while(number!=0):
    digit = number%10
    count +=1
    number = number//10
total = 0
while(number_copy!=0):
    digit = number_copy%10
    exponent = digit **count
    total = total + exponent
    number_copy = number_copy//10
print(total)