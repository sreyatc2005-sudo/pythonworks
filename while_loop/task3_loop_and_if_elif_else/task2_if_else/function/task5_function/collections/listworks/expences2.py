expences = [870,670,780,1200,1300,1400,870]
total = 0
for exp in expences:
    total += exp
print("total exp",total)
avg = total/len(expences)
print("avg",avg)
for exp in expences:
    if exp>avg:
        print(exp)
costly_exp = expences[0]
for exp in expences:
    if exp>costly_exp:
        costly_exp = exp
print("costly expences=",costly_exp)
min_exp = expences[0]
for exp in expences:
    if exp<min_exp:
        min_exp = exp
print("minimum expences=",min_exp)
    