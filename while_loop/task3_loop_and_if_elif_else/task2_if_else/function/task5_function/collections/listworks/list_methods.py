"""
class lists:
 def append(self,object) # add object at end of the list
 def insert(self,index,element) # add object at specified index
 def pop(self,index=-1) # remove the element at specified index
 def remove(self,element0) # remove first occurance of element
 def index(self,element) # return index position of first occurance of element
 def count(self,element) # return number of occurance of element
 def reverse(self) # reverse the list
 def sort(self,reverse=False)
 """

orders = ["tea","coffee","juice","dosa"]

#add object at end of the list
orders.append("friedrice")
print(orders)

#add object specified index
orders.insert(2,"idly")
print(orders)

#remove indexed element
orders.pop()
print(orders)

orders.pop(2)
print(orders)

#remove first occurance
orders.remove("juice")
print(orders)

#return index position
pop = orders.index("coffee")
print(pop)

#return no: of occurance
frequency = orders.count("tea")
print(frequency)

#return 0
frequency = orders.count("teas")
print(frequency)

#reverse the list
orders.reverse()
print(orders)

orders.sort() #ascending order
print(orders)

orders.sort(reverse=True) #descending order
print(orders)

