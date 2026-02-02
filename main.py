# Main was done by Gafurjon
from getpass import getpass  # hides password when typing
import security  # Connect Ricky's file
import database  # Connect to Ahmet's file


def menu():  # Initial layout
    while True:
        print("\n--- Secure Login System ---")  # Title
        print("1. Login")  # User options
        print("2. Register")
        print("3. Exit")
        choice = input("Select (1-3): ").strip()  # User input
        if choice == "3":
            print("Exiting... Bye!")
            break
        else:
            directory(choice)


def directory(choice):
    if choice == "1":
        login()  # Link to login function

    elif choice == "2":
        register()  # Link to register function

    else:
        print("Invalid option. Try again.")


def login():  # Log in once you have registered
    print("\n[Login]")
    username = input("Username: ").strip()
    password = getpass("Password: ")  # hidden input

    user_data = database.find_user(username)

    if user_data:
        stored_salt = user_data[0]
        stored_hash = user_data[1]
        if security.verify_password(stored_salt, stored_hash, password):
            print(f"Welcome {username} all data is correct")
        else:
            print("Login not possible. wrong password")
    else:
        print("Login not possible, user not found")


def register():  # Register first thing to upload to database
    print("\n[Register]")
    username = input("Choose username: ").strip()  # User's user input

    while True:
        password = getpass("Choose password: ")
        # Checking it meets password req.
        valid_password = security.validate_password(password)
        # Connect to Ricky's file

        if valid_password == True:
            break

    confirm = getpass("Confirm password: ")

    if password != confirm:
        # Double check if user knows their password
        print("Passwords do not match.")
        return
    # Create the salt and hash for the password
    salt, hash_password = security.hash_password(password)
    # Connect to Ricky's file

    if database.add_user(username, salt, hash_password):
        print("User registered succesfully")
    else:
        print("Error: Username taken")


if __name__ == "__main__":
    database.initialize_database()
    menu()
