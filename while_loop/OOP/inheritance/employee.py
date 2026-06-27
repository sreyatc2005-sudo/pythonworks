class Employee:
    def __init__(self,name,id,dept):
        self.name = name
        self.id=id
        self.dept=dept
    def display(self):
        print(self.name,self.id,self.dept)
class Developer(Employee):
    def __init__(Self,name,id,dept,language,frame_work):
        super().__init__(name,id,dept)
        Self.language=language
        Self.frame_work=frame_work
    def display_developer(self):
        print(self.language,self.frame_work)
Developer_instance=Developer("vipin",101,"developer","python","django")
Developer_instance.display()
Developer_instance.display_developer()      