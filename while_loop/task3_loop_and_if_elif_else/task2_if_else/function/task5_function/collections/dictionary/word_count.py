words = ["hello","hai","hai","hai","hello"]
char_count = {}
for w in words:
    if w in char_count:
        char_count[w] +=1
    else:
        char_count[w]=1
print(char_count)
        
