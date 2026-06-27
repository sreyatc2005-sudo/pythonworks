product = {"id":101,"title":"elite","price":200,"category":"cake"}
print(product["price"])
print(product["category"])
for k in product:
    print(k,":",product[k])
product["price"]=250 #update
print(product)
product["flavore"]="choclate" #add
print(product)
