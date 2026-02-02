# Database was done by Ahmet
import sqlite3  # Allows database creation

database_name = "users.db"


def initialize_database():

    # Opens the file or creates it if non existent
    file_connection = sqlite3.connect(database_name)

    cursor = file_connection.cursor()

    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS users( 
            username TEXT PRIMARY KEY,
            salt TEXT NOT NULL,
            hash TEXT NOT NULL)
                """)  # creates spreadsheet with name users, username can't be repeated

    file_connection.commit()  # saves database when you close program
    file_connection.close()  # closes program to not run in background


def add_user(username, salt, hash):
    try:
        file_connection = sqlite3.connect(database_name)  # Opens file
        cursor = file_connection.cursor()
        cursor.execute("INSERT INTO users(username, salt, hash) VALUES(?,?,?)",
                       (username, salt, hash))  # Create new row in users db
        # (???) runs it as plain text instead of code, making hacking and deleting users not easy
        file_connection.commit()
        file_connection.close()
        return True
    except sqlite3.IntegrityError:
        # If a username is repeated this prevents code from crashing. instead returns false
        return False


def find_user(username):
    file_connection = sqlite3.connect(database_name)
    cursor = file_connection.cursor()
    # indicates to the salt and hash and the user looks for match
    cursor.execute(
        "SELECT salt, hash FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()  # Gives the result of the search
    file_connection.close()
    return result
