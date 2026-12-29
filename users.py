import hashlib

users = {}

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    print("\n--- Register ---")
    username = input("Enter a username: ").strip()
    if username in users:
        print("This username is already taken. Try again.")
        return False
    password = input("Enter a password: ").strip()
    users[username] = hash_password(password)
    print("Registration successful!")
    return True

def login():
    print("\n--- Login ---")
    username = input("Enter your username: ").strip()
    password = input("Enter your password: ").strip()
    if username in users and users[username] == hash_password(password):
        print("Login successful! Welcome,", username)
        return True
    else:
        print("Invalid username or password. Try again.")
        return False
