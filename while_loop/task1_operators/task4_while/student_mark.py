
total_marks = 0
count = 0

while(True):
    marks = int(input("Enter marks: "))

    if marks == -1:
        break

    total_marks = total_marks + marks
    count = count + 1

if count > 0:
    average = total_marks / count
    print("Total Students =", count)
    print("Average Marks =", average)
else:
    print("No marks entered")
