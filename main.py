from getpass import getpass
import os, sys
import vault, ui, key, config, password_generator

def main():
    ui.clear()

    while True:
        print("--------------^--------------")
        print("     1. Add Password")
        print("     2. Search Password")
        print("     3. Delete Password")
        print("     4. Update Password")
        print("     5. View Saved Accounts")
        print("     6. Generate Password")
        print("     7. Exit")
        print("--------------=--------------")

        choice = input("Enter your choice: ")
        ui.clear()

        if choice=="1":
            website, username = ui.get_info()
            password = getpass("Password: ")

            record = {
                "website": website,
                "username": username,
                "password": password
            }

            vault.data.append(record)
            vault.dump_data(pk)

            ui.clear()
            print("------------------\nPassword saved successfully.\n------------------")
            ui.pause()

        elif choice=="2":
            website, username = ui.get_info()

            for item in vault.data:
                if item["website"] == website and item["username"] == username:
                    ui.clear()
                    print(f'------------------\nYour password is: {item["password"]}\n------------------')
                    break

            else:
                ui.clear()
                print("------------------\nPassword not found.\n------------------")

            ui.pause()

        elif choice=="3":
            website, username = ui.get_info()

            for item in vault.data:
                if item["website"] == website and item["username"] == username:
                    vault.data.remove(item)

                    ui.clear()
                    print("------------------\nRecord deleted successfully.\n------------------")
                    break

            else:
                ui.clear()
                print("------------------\nRecord not found.\n------------------")

            vault.dump_data(pk)
            ui.pause()

        elif choice=="4":
            website, username = ui.get_info()

            for item in vault.data:
                if item["website"] == website and item["username"] == username:
                    password = getpass("Current Password: ")
                    readable_password = item["password"]

                    if readable_password == password:
                        ui.clear()

                        new_password = getpass("New Password: ")
                        confirm_password = getpass("Confirm New Password: ")

                        if new_password == confirm_password:
                            item["password"] = new_password
                            vault.dump_data(pk)

                            ui.clear()
                            print("------------------\nPassword updated successfully.\n------------------")
                            break

                        else:
                            ui.clear()
                            print("------------------\nNew passwords do not match.\nTry again.\n------------------")
                            break

                    else:
                        ui.clear()
                        print("------------------\nCurrent password is incorrect.\n------------------")
                        break

            else:
                ui.clear()
                print("------------------\nRecord not found.\n------------------")

            ui.pause()

        elif choice=="5":
            if not vault.data:
                ui.clear()
                print("------------------\nNo saved accounts.\n------------------")

            else:
                ui.clear()
                print("------------------")

                for idx, item in enumerate(vault.data, start=1):
                    print(f"{idx}.")
                    print(f"Website / Application: {item['website']}")
                    print(f"Username: {item['username']}")
                    print("------------------")

            ui.pause()

        elif choice=="6":
            password = password_generator.generate_password()
            if password is not None:
                print(f"------------------\nGenerated password: {password}\n------------------")
                ui.pause()

        elif choice=="7":
            break

        else:
            print("------------------\nInvalid input.\nTry again.\n------------------")
            ui.pause()

if __name__ == "__main__":
    ui.clear()
    if not config.AUTH_PATH.exists():
        if config.VAULT_PATH.exists():
            while True:
                print("""------------------
    Error: auth.json is missing.

    The existing vault cannot be recovered without the original auth.json.


    [R] Remove existing vault and create a new one
    [E] Exit
------------------""")
                x = input(">> ").lower()
                if x == "r":
                    ui.clear()
                    os.remove(config.VAULT_PATH)
                    print("------------------\nVault.enc removed successfully.\nNew vault created successfully.\nPlease restart the program to continue.\n------------------")
                    ui.exit()
                elif x == "e":
                    ui.clear()
                    sys.exit()
                else:
                    ui.clear()
                    print("------------------\nInvalid input.\nTry again.\n------------------")
                    ui.pause()
        pk = key.get_key()
        vault.new_vault(pk)
    else:
        pk = key.get_key()

        if not config.VAULT_PATH.exists():
            vault.new_vault(pk)
    vault.load_data(pk)
    main()