import os
import sys
import json
import base64
from pathlib import Path
from getpass import getpass
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

data = None
VAULT_PATH = Path(__file__).parent / "vault.enc"
AUTH_PATH = Path(__file__).parent / "auth.json"

def master():
    kdf_iterations = 1_200_000

    if not AUTH_PATH.exists():
        master_password = getpass("Enter your master password: ")

        if not master_password:
            print("Password cannot be empty.")
            sys.exit()

        confirm_master_password = getpass("Confirm your master password: ")
        clear()

        if master_password != confirm_master_password:
            print("Passwords do not match.")
            sys.exit()

        salt = os.urandom(16)

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            salt=salt,
            length=32,
            iterations=kdf_iterations
        )

        derived_key = kdf.derive(master_password.encode("utf-8"))

        record = {
            "salt": salt.hex()
        }

        with open(AUTH_PATH, "w", encoding="utf-8") as f:
            json.dump(record, f, indent=4, ensure_ascii=False)

    else:
        try:
            with open(AUTH_PATH, "r", encoding="utf-8") as f:
                record = json.load(f)

            salt = bytes.fromhex(record["salt"])

        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            print("The auth.json is corrupted.")
            sys.exit()

        master_password = getpass("Enter your master password: ")

        clear()

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            salt=salt,
            length=32,
            iterations=kdf_iterations
        )

        derived_key = kdf.derive(master_password.encode("utf-8"))

    key = base64.urlsafe_b64encode(derived_key)
    return key

def clear():
    os.system("cls" if os.name=="nt" else "clear")

def dump_data():
    json_data = json.dumps(data, indent=4, ensure_ascii=False)
    encrypted_data = pk.encrypt(json_data.encode("utf-8"))

    with open(VAULT_PATH, "wb") as f:
        f.write(encrypted_data)

def load_data():
    global data, pk

    while True:
        try:
            with open(VAULT_PATH, "rb") as f:
                decrypted_json = pk.decrypt(f.read()).decode("utf-8")

            data = json.loads(decrypted_json)
            return

        except InvalidToken:
            print("""------------------
Unable to decrypt the vault.

Possible reasons:
- Wrong master password
- Corrupted vault
- Mismatched vault/auth files

[R] Retry password
[N] Create new vault (all data will be lost)
[E] Exit
------------------""")

            x = input(">> ").lower()
            clear()

            if x == "r":
                pk = Fernet(master())
                continue

            elif x == "n":
                new_vault()
                return

            elif x == "e":
                sys.exit()

            else:
                print("------------------\nInvalid input.\nTry again.\n------------------")
                pause()

        except json.JSONDecodeError:
            print("""------------------
Vault data is corrupted.

[N] Create new vault (all saved passwords will be lost)
[E] Exit
------------------""")

            x = input(">> ").lower()
            clear()

            if x == "n":
                new_vault()
                return

            elif x == "e":
                sys.exit()

            else:
                print("------------------\nInvalid input.\nTry again.\n------------------")
                pause()

def new_vault():
    global data

    data = []
    dump_data()

def pause():
    input("Press Enter to continue...")
    clear()

def get_info():
    website = input("Website / Application: ")
    username = input("Username: ")

    return website, username

def main():
    clear()

    while True:
        print("--------------^--------------")
        print("     1. Add Password")
        print("     2. Search Password")
        print("     3. Delete Password")
        print("     4. Update Password")
        print("     5. View Saved Accounts")
        print("     6. Exit")
        print("--------------=--------------")

        choice = input("Enter your choice: ")
        clear()

        if choice=="1":
            website, username = get_info()
            password = getpass("Password: ")

            record = {
                "website": website,
                "username": username,
                "password": password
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
                    print(f'------------------\nYour password is: {item["password"]}\n------------------')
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
                    readable_password = item["password"]

                    if readable_password == password:
                        clear()

                        new_password = getpass("New Password: ")
                        confirm_password = getpass("Confirm New Password: ")

                        if new_password == confirm_password:
                            item["password"] = new_password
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
    clear()

    if not AUTH_PATH.exists():
        if VAULT_PATH.exists():
            print("Error: auth.json is missing, but vault.enc exists.\nThe existing vault cannot be recovered without the original auth.json.")
            sys.exit()

        pk = Fernet(master())
        new_vault()

    else:
        pk = Fernet(master())

        if not VAULT_PATH.exists():
            new_vault()

    load_data()
    main()