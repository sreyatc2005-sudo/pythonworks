class Mother:
    def dance(self):
        print("mother dancing skill")
class Father:
    def coding(self):
        print("father coding skill")
class Child(Mother,Father):
    def sleeping(self):
        print("sleeping skill")
chid_instance=Child()
chid_instance.sleeping()
chid_instance.coding()
chid_instance.dance()
       