from cryptography.fernet import Fernet
import os

# Run this only once to create key.key
# def write_key():
#     key = Fernet.generate_key()
#     with open("key.key", "wb") as key_file:
#         key_file.write(key)
#
# write_key()


def load_key():
    with open("key.key", "rb") as file:
        return file.read()


master_pwd = input("What is the master password? ")

# Load encryption key
key = load_key()
fer = Fernet(key)


def view():
    if not os.path.exists("passwords.txt"):
        print("\nNo passwords saved yet.\n")
        return

    with open("passwords.txt", "r") as f:
        for line in f:
            line = line.strip()

            if not line:
                continue

            try:
                user, encrypted_pwd = line.split("|")
                decrypted_pwd = fer.decrypt(encrypted_pwd.encode()).decode()

                print(f"User: {user} | Password: {decrypted_pwd}")

            except Exception:
                print("Skipping invalid entry.")


def add():
    name = input("Account Name: ")
    pwd = input("Password: ")

    encrypted_pwd = fer.encrypt(pwd.encode()).decode()

    with open("passwords.txt", "a") as f:
        f.write(f"{name}|{encrypted_pwd}\n")

    print("Password Saved Successfully!\n")


while True:
    mode = input(
        "\nWould you like to add a new password or view existing ones "
        "(add/view/q): "
    ).lower()

    if mode == "q":
        print("Goodbye!")
        break

    elif mode == "view":
        view()

    elif mode == "add":
        add()

    else:
        print("Invalid option. Please enter add, view or q.")