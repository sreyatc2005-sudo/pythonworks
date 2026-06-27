# nums = [10,11,12,11,13,14,15]
# num_dictionary = {}
# for num in nums:
#     if num in num_dictionary:
#         num_dictionary[num]+=1
#     else:
#         num_dictionary[num]=1
# print(num_dictionary)
# for k,v in num_dictionary.items():
#     if v>1:
#         print(k)


#duplicate

nums = [10,11,12,11,13,14,15]
num_dictionary = {}
for num in nums:
    num_dictionary[num] = nums.count(num)
print(num_dictionary)
for k,v in num_dictionary.items():
    if v>1:
        print(k)