class Calculator:
    def eval(self,*args,**kwargs):
        if kwargs["operand"]=="+":
            print(sum(args))
        elif kwargs["operand"]=="*":
            result = 1
            for num in args:
                result=result*num
            print(result)
        elif kwargs["operand"]=="min":
            print(min(args))
        elif kwargs["operand"]=="max":
            print(max(args))
        elif kwargs["operand"]=="sort":
            print(sorted(args))

calc_instance = Calculator()
calc_instance.eval(10,20,30,40,operand="+")
calc_instance.eval(10,20,30,40,operand="*")
calc_instance.eval(10,20,30,40,operand="min")
calc_instance.eval(10,20,30,40,operand="max")
calc_instance.eval(40,20,30,10,operand="sort")