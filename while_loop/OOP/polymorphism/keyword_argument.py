def student(**kwargs):  # **kwargs [key word argument] as dictionary
    print(kwargs)
    print(kwargs["roll"])
student(roll=1234,name="ajith",course="django")
