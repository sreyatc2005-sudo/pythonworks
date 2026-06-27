class Expence:
    def __init__(self):
        self.expence=[]
    def post(self,**exp):
        self.expence.append(exp)
        print("expence has been added....")
    def get(self):
        print(self.expence)
    def retrieve(self,id=None):
        exp=[e for e in self.expence if e["id"]==id]
        print(exp)
    def put(self,id=None,**exp):
        exp=[e for e in self.expence if e["id"]==id][0]
        exp.update(exp)
        print("expence has been updated....")
    def delete(self,id=None):
        exp=[e for e in self.expence if e["id"]==id][0]
        self.expence.remove(exp)
        print("expence has been deleted....")
exp_instance = Expence()
exp_instance.post(id=1,price=500,category="food")
exp_instance.post(id=2,price=5000,category="cloths")
exp_instance.post(id=3,price=3000,category="cosmetics")
exp_instance.put(id=2,price=7000)
exp_instance.delete(id=1)
exp_instance.get()
exp_instance.retrieve(3)