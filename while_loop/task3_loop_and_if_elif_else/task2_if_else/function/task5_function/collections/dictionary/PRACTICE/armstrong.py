num = 153
numcopy = num
count =0
while(num!=0):
    ld = num%10
    count +=1
    num = num //10
total = 0
while(numcopy!=0):
    ld = numcopy%10
    exp = ld**count
    total +=exp
    numcopy= numcopy//10
print(total)

    
        