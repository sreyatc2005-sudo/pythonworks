def calculate_grade(marks):
    if marks>=90:
        return "A+"
    elif marks>=70:
        return "A"
    elif marks>=50:
        return "B"
    else:
        return "fail"
print(calculate_grade(75))
print(calculate_grade(90))
