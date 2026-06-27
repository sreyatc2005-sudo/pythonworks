class Vehicle:
    def __init__(self,brand,model,rental_price_per_day):
        self.brand=brand
        self.model = model
        self.rental_price_per_day=rental_price_per_day
class Car(Vehicle):
    def __init__(self,brand,model,rental_price_per_day,fuel_type):
        super().__init__(brand,model,rental_price_per_day)
        self.fuel_type=fuel_type
    def display(self):
        print("brand:",self.brand)
        print("model:",self.model)
        print("rental price per day:",self.rental_price_per_day)
        print("fuel type:",self.fuel_type)
    def rental_cost(self,days):
        print("total rental cost:",self.rental_price_per_day*days)
car_instance=Car("toyota","innova",200,"diesel")
car_instance.display()
car_instance.rental_cost(5)

        