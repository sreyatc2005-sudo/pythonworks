class CalorieTracker:
    def __init__(Self):
        Self.foodlogs =[]
    def post(self,**logs):
        self.foodlogs.append(logs)
        print("food has been added....")
    def get(self):
        print(self.foodlogs)
    def retrieve(self,id=None):
        data = [f for f in self.foodlogs if f["id"]==id][0]
        print(data)
    def put(self,id=None,**logs):
        data = [f for f in self.foodlogs if f["id"]==id][0]
        data.update(logs)
        print("food has been udated....")
    def delete(self,id=None):
        data=[f for f in self.foodlogs if f["id"]==id][0]
        self.foodlogs.remove(data)
        print("data has been deleted....")
calorie_instance = CalorieTracker()
calorie_instance.post(id=1,name="puttu",calorie=180,meal_type="breakfast")
calorie_instance.post(id=2,name="biriyani",calorie=180,meal_type="lunch")
calorie_instance.post(id=3,name="chappathi",calorie=180,meal_type="dinner")
calorie_instance.get()
calorie_instance.retrieve(2)
calorie_instance.put(id=3,meal_type="breakfast")
calorie_instance.delete(2)




        