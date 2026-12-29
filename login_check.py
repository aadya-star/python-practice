# Takes Username and Password as input and checks if they are correct or not.
username = "aadya@10"
password = "aadya_101"
username_input = input("Enter your username: ").lower().strip()
password_input = input("Enter your password: ")
if username_input == username and password_input == password:
    print("Login Successful!")
else:
    print("Wrong username or password. Please try again.")