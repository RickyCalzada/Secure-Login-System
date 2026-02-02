# Security was done by Ricky
import secrets  # A safer way to randomize values
import hashlib  # PBKDF2 so we can use it
import re  # Regex


def hash_password(normal_password):  # Process of converting password to hash
    salt = secrets.token_hex(16)  # Adding a salt for password
    byte_salt = salt.encode()  # Convert the salt to byte
    byte_password = normal_password.encode()  # Convert password to bytes
    # Secure hash algorithm SHA256 is standard, the password,
    hash = hashlib.pbkdf2_hmac('sha256', byte_password, byte_salt, 600000)
    # salt, and iterations(how many times it hashes)
    hex_hash = hash.hex()  # Turn hash to hex so it is readable
    return salt, hex_hash


# Check if input password matches
def verify_password(stored_salt, stored_hash, password_input):
    byte_password = password_input.encode()  # Turn password to byte
    byte_salt = stored_salt.encode()  # Turn salt to byte
    # Insert the password submitted by user and the salt,
    new_hash = hashlib.pbkdf2_hmac('sha256', byte_password, byte_salt, 600000)
    # with same iterations
    hex_hash = new_hash.hex()  # Makes the new hash
    # The new hash should match with the stored hash
    return secrets.compare_digest(stored_hash, hex_hash)


def validate_password(password):  # Adds requirements for the password input
    if len(password) < 8:
        print("Password needs to be at least 8 characters long")
        return False

    if not re.search(r"[A-Z]", password):
        print("Password requieres uppercase letter")
        return False

    if not re.search(r"\d", password):
        print("Password requires a number")
        return False

    if not re.search(r"[^a-zA-Z0-9]", password):
        print("Password requires a symbol")
        return False

    return True
