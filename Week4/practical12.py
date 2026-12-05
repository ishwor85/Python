#login system
def login(username, password):
    if username == ad and password == passw:
        return "Login Successfull"
    else:
        return "Invalid username or password"
ad="admin"
passw=12345
username=str(input("Enter the username:"))
password=int(input("Enter the password:"))
print(login(username, password))
