"""
class dict:
 #def keys(self) return  all keys
 #def values(self) return all values
 #items(self) return all key value pairs

"""

roman = {"I":1,"V":5,"X":10}
roman["L"]=50
roman["C"]=100
roman["D"]=500
roman["M"]=1000
print("keys")
for k in roman.keys():
    print(k)
print("values")
for v in roman.values():
    print(v)
print("key and value")
for k,v in roman.items():
    print(k,v)
print(roman["I"])