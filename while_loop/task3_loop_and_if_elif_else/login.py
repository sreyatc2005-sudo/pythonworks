correct_username = "admin"
correct_password = "1234"

username = input("Enter username: ")
password = input("Enter password: ")

if username == correct_username and password == correct_password:
    print("Login Successful")
elif username == correct_username:
    print("Incorrect Password")
else:
    print("User not found")