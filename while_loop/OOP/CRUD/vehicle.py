# used vehicle crud {id,name owner type running_km,condition,location,model}
class Vehicle:
    def __init__(self):
        self.used_vehicle = []
    def post(self,**kwargs):
        self.used_vehicle.append(kwargs)
        print("used vehicle has been added....")
    def get(self):
        print(self.used_vehicle)
    def retrieve(self,id=None):
        data = [v for v in self.used_vehicle if v["id"]==id]
        print(data)
    def put(self,id=None,**kwargs):
        data = [v for v in self.used_vehicle if v["id"]==id][0]
        data.update(kwargs)
        print("used vehicle has been updated....")
    def delete(self,id=None):
        data = [v for v in self.used_vehicle if v["id"]==id][0]
        self.used_vehicle.remove(data)
        print("used vehicle has been deleted....")
vehicle_instance=Vehicle()
vehicle_instance.post(id=1,name="innova",owner_type="first owner",running_km=85,condition="bad",location="kochi",model="2020")
vehicle_instance.post(id=2,name="bmw",owner_type="second owner",running_km=75,condition="good",location="trissure",model="2019")
vehicle_instance.post(id=3,name="benz",owner_type="first owner",running_km=95,condition="good",location="pkd",model="2021")
vehicle_instance.get()
vehicle_instance.retrieve(2)
vehicle_instance.put(id=3,owner_type="secon owner",condition="bad")
vehicle_instance.delete(id=1)

    
