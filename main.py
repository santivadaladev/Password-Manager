from app.manager import PasswordManager
from app.password_generator import generate_password

master = input("Master Password: ")
manager = PasswordManager(master)

while True:
    print("\n=== Secure Password Manager ===")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("> ")

    if choice == "1":
        service = input("Service: ")
        username = input("Username: ")
        password = input("Password: ")
        manager.add_password(service, username, password)
        print("Saved.")

    elif choice == "2":
        try:
            for item in manager.get_passwords():
                print("-" * 30)
                print(f"Service : {item['service']}")
                print(f"Username: {item['username']}")
                print(f"Password: {item['password']}")
        except Exception:
            print("Wrong master password.")

    elif choice == "3":
        print(generate_password())

    elif choice == "4":
        break
