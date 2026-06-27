attended_class = 42
total_classes = 50

attendance_percentage = (attended_class / total_classes) * 100
print("Attendance Percentage =", attendance_percentage)


if attendance_percentage >= 75:
    print("Eligible")
else:
    print("Not Eligible")
