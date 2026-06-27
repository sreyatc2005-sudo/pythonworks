class Vehicle:
    name:str
    price:str
    fuel_type:str
    def start(self):
        print("vehicle starting....")
    def accelerate(self):
        print("vehicle accelerate....")
    def stop(self):
        print("vehicle stop")

# object_name = className()
pulsar = Vehicle()
passion_pro = Vehicle()
pulsar.start()
passion_pro.start()

