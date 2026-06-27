class DietLense:
    def __init__(self,name,age,height,weight,gender):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight
        self.gender = gender
        self.food_logs = list()
    def add_food_log(self,name = None,calorie=None,meal_type=None):
        self.food_logs.append({"name":name,"calorie":calorie,"meal_type":meal_type})
    def list_food_logs(self):
        print(self.food_logs)
    def summary(self):
        all_calories = [log["calorie"]for log in self.food_logs]
        print("total calorie",sum(all_calories))
        meal_summary = {}
        for log in self.food_logs:
            meal_type = log["meal_type"]
            calorie = log["calorie"]
            if meal_type in meal_summary:
                meal_summary[meal_type]+=calorie
            else:
                meal_summary[meal_type]=calorie
        print("meal type summary",meal_summary)
def_lense_instance = DietLense("anu",20,165,55,"female")
def_lense_instance.add_food_log(name="puttu",calorie=180,meal_type="breakfast")
def_lense_instance.add_food_log(name="dosa",calorie=120,meal_type="breakfast")
def_lense_instance.add_food_log(name="fried rice",calorie=180,meal_type="lunch")
def_lense_instance.list_food_logs()
def_lense_instance.summary()