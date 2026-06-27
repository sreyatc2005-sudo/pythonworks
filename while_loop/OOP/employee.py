class Employee :
    name : str
    designation : str
    salary : int
    gender : str

    def set_attrs(self,name,designation,salary,gender) :
        self.name = name
        self.designation = designation
        self.salary = salary
        self.gender = gender
    def display_attrs(self):
        print(self.name,self.designation,self.salary,self.gender)

emp1 = Employee()
emp2 = Employee()
emp1.set_attributes ("anu","qa","15000","female")
emp2.set_attributes("aju","qa","20000","male")
emp1.display_attres()