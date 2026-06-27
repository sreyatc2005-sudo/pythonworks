class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class Student(User):
    def __init__(self, username, email, course, progress):
        super().__init__(username, email)
        self.course = course
        self.progress = progress

    def display(self):
        print("Username:", self.username)
        print("email:",self.email)
        print("Course:", self.course)
        print("Progress:", self.progress, "%")

        if self.progress == 100:
            print("Course Completed")
        else:
            print("Course Not Completed")

s = Student("sreya123", "sreya@gmail.com", "Python", 100)
s.display()