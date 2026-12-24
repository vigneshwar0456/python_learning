def validate_login(username, password):
    if username == "admin":
        if password == "1234":
            return "Login successful"
        else:
            return "Incorrect password"
    else:
        return "Invalid username"


username = input("Enter username: ")
password = input("Enter password: ")

print(validate_login(username, password))