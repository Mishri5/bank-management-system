import auth

user = input("What do you want (Register/Login): ")

if user.lower() == "register":
    auth.register()

elif user.lower() == "login":
    auth.login()

else:
    print("Invalid choice.")