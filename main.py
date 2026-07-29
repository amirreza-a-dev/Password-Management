import os
import sys
import json
from pathlib import Path
from getpass import getpass
from cryptography.fernet import Fernet

data = None
VAULT_PATH = Path(__file__).parent / "vault.json"
KEY_PATH = Path(__file__).parent / "key.key"

def clear():
    os.system("cls" if os.name=="nt" else "clear")

def dump_data():
    with open(VAULT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_data():
    global data
    try:
        with open(VAULT_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        print("Error: vault.json is corrupted or contains invalid JSON.")
        while True:
            x = input("Create a new empty vault? [Y/n] ")
            if x.lower() == "y":
                new_file()
                print("------------------\nVault recreated successfully.\n------------------")
                pause()
                break
            elif x.lower() == "n":
                print("------------------\nYou can modify vault.json manually.\n------------------")
                pause()
                break
            else:
                print("------------------\nInvalid input.\nTry again.\n------------------")
                pause()
        sys.exit()

def new_file():
    global data
    data = []
    with open(VAULT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)

def pause():
    input("Press Enter to continue...")
    clear()

def get_info():
    website = input("Website / Application: ")
    username = input("Username: ")
    return website, username

def generate_key():
    key = Fernet.generate_key()
    with open(KEY_PATH, "wb") as f:
        f.write(key)

def use_key():
    if not KEY_PATH.exists():
        generate_key()
    with open(KEY_PATH, "rb") as f:
        return f.read()

if not VAULT_PATH.exists():
    new_file()
load_data()

key = use_key()
pk = Fernet(key)

def main():
    while True:
        print("------------^------------")
        print("     1. Add Password")
        print("     2. Search Password")
        print("     3. Delete Password")
        print("     4. Update Password")
        print("     5. View Saved Accounts")
        print("     6. Exit")
        print("------------=------------")
        choice = input("Enter your choice: ")
        clear()
        if choice=="1":
            website, username = get_info()
            password = getpass("Password: ")
            token = pk.encrypt(password.encode("utf-8"))
            record = {
                "website" : website,
                "username" : username,
                "password" : token.decode("utf-8")
            }
            data.append(record)
            dump_data()
            clear()
            print("------------------\nPassword saved successfully.\n------------------")
            pause()

        elif choice=="2":
            website, username = get_info()
            for item in data:
                if item["website"] == website and item["username"] == username:
                    clear()
                    print(f'------------------\nYour password is: {pk.decrypt(item["password"].encode("utf-8")).decode("utf-8")}\n------------------')
                    break
            else:
                clear()
                print("------------------\nPassword not found.\n------------------")
            pause()

        elif choice=="3":
            website, username = get_info()
            for item in data:
                if item["website"] == website and item["username"] == username:
                    data.remove(item)
                    clear()
                    print("------------------\nRecord deleted successfully.\n------------------")
                    break
            else:
                clear()
                print("------------------\nRecord not found.\n------------------")
            dump_data()
            pause()

        elif choice=="4":
            website, username = get_info()
            for item in data:
                if item["website"] == website and item["username"] == username:
                    password = getpass("Current Password: ")
                    readable_password = pk.decrypt(item["password"]).decode("utf-8")
                    if readable_password == password:
                        clear()
                        new_password = getpass("New Password: ")
                        confirm_password = getpass("Confirm New Password: ")
                        if new_password == confirm_password:
                            token = pk.encrypt(new_password.encode("utf-8"))
                            item["password"] = token.decode("utf-8")
                            dump_data()
                            clear()
                            print("------------------\nPassword updated successfully.\n------------------")
                            break
                        else:
                            clear()
                            print("------------------\nNew passwords do not match.\nTry again.\n------------------")
                            break
                    else:
                        clear()
                        print("------------------\nCurrent password is incorrect.\n------------------")
                        break
            else: 
                clear()
                print("------------------\nRecord not found.\n------------------")
            pause()
        
        elif choice=="5":
            if not data:
                clear()
                print("------------------\nNo saved accounts.\n------------------")
            else:
                clear()
                print("------------------")
                for idx, item in enumerate(data, start=1):
                    print(f"{idx}.")
                    print(f"Website / Application: {item['website']}")
                    print(f"Username: {item['username']}")
                    print("------------------")
            pause()

        elif choice=="6":
            break

        else:
            print("------------------\nInvalid input.\nTry again.\n------------------")
            pause()    


if __name__ == "__main__":
    main()