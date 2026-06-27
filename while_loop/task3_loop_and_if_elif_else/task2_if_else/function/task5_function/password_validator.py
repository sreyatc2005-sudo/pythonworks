def validate_password(password):
    if len(password) < 8:
        return "too short"
    has_number = False
    for ch in password:
        if ch.isdigit():
            has_number = True
    if has_number:
        return "vlid password"
    else:
        return "password must contain a number"
password = input("enter passwprd....")
print(validate_password(password))