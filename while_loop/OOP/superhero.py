class Superhero:
    neme:str
    power:str
    universe:str
    def __init__(self,name,power,universe):
        self.name = name
        self.power = power
        self.universe = universe
    def display_attrs(self):
        print(f"name {self.name} super powers {self.power} universe {self.universe}")
hero_instance = Superhero("minnalmurali","run","basil")
hero_instance.display_attrs()
