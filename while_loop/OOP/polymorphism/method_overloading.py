class Calculator:
    def add(self,num1,num2):
        return num1+num2
    def add(self,num1,num2,num3):
        return num1+num2+num3
    def add(self,num1,num2,num3,num4):
        return num1+num2+num3+num4

calc_instance = Calculator()
calc_instance.add(2,2)     
calc_instance.add(2,2,2)     
calc_instance.add(2,2,2,2)     