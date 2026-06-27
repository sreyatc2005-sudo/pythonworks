class GrandParent:
    def properties(self):
        print("grand parent properties....")
class Parent(GrandParent):
    def house(self):
        print("parent house....")
class Child(Parent):
    def social_media_accounts(self):
        print("child social media account....")
Child_instance = Child()
Child_instance.social_media_accounts()
Child_instance.house()
Child_instance.properties()
      