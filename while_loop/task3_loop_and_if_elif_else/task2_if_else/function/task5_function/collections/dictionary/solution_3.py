arr = [2,3,4,5]
left = 0
right = len(arr)-1
target = 8
while(left<right):
    cur_sum = arr[left]+arr[right]
    if cur_sum==target:
        print(arr[right],arr[left])
        left+=1
        right-=1
    elif cur_sum<target:
        left+=1
    else:
        cur_sum = arr[left]+arr[right-1]
        right-=1        