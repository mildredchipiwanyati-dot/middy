def login():
    print("=== Login Simulator ===")

    credentials = {
        "Mildred": "1234",

    }

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username in credentials and credentials[username] == password:
        print(f"Login successful. Welcome, {username}!")
    else:
        print("Invalid username or password.")

login()