import json

def save_user_data(data, filename="data storage/userdata.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Data saved to {filename}")


a = input("Hey there, We are delighted to have you here!")
b = input("Enter your name: ")
c = int(input("Enter your age: "))
if c >= 18:
    print("Do you want to explore the new features of our application?")
elif c == 0:
    print ("You are not born yet, please enter a valid age.")
elif c <= 75:
    print("You are not eligible to explore the new features of our application.")
else:
    print("Sorry, you must be at least 18 years old to explore the new features of our application.")
d = input("Do you want to continue? (yes/no): ")

e = input("Enter your email address: ")

while not (e.endswith("@gmail.com") or e.endswith("@yahoo.com") or e.endswith("@outlook.com") or e.endswith("@hotmail.com") or e.endswith("@vitap.ac.in")):
    print("Invalid email address. Please enter a valid email address.")
    e = input("Enter a valid email address: ")

print("Redirecting to the login page...")
login = input("Do you want to login or create a new account? (login/create): ")


if login.lower() == "login":
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    print("Logging in...")

else:
    new_username = input("Enter a new username: ")
    new_password = input("Enter a new password: ")

    import re
    password_pattern = r'^(?=.*[A-Z])(?=.*@).{9,15}$'

    if new_password == new_username:
        print("Your password cannot be the same as your username.")

    elif not re.match(password_pattern, new_password):
        print("Password must be 9-15 characters, include at least one capital letter, and contain '@'.")

    else:
        print("Creating a new account...")
        user_data = {
            "username": new_username,
            "password": new_password
        }
        save_user_data(user_data)