numbers = [10,11,12,7,8,9,10,15]
max_num = numbers[0]
max_count = numbers.count(numbers[0])
for num in numbers:
    if numbers.count(num) > max_count:
        max_count = numbers.count(num)
        max_num = num
print("mode",max_num)