import json
import sys
from cryptography.fernet import InvalidToken
import config, ui

data = None

def dump_data(pk):

    json_data = json.dumps(data, indent=4, ensure_ascii=False)
    encrypted_data = pk.encrypt(json_data.encode("utf-8"))

    with open(config.VAULT_PATH, "wb") as f:
        f.write(encrypted_data)

def load_data(pk):
    global data

    while True:
        try:
            with open(config.VAULT_PATH, "rb") as f:
                decrypted_json = pk.decrypt(f.read()).decode("utf-8")

            data = json.loads(decrypted_json)
            return

        except (InvalidToken, json.JSONDecodeError):
            print("""------------------
Unable to decrypt the vault.

Possible reasons:
- Corrupted vault
- Mismatched vault/auth files

[N] Create new vault (all data will be lost)
[E] Exit
------------------""")

            x = input(">> ").lower()
            ui.clear()

            if x == "n":
                new_vault(pk)
                return

            elif x == "e":
                sys.exit()

            else:
                print("------------------\nInvalid input.\nTry again.\n------------------")
                ui.pause()

def new_vault(pk):
    global data

    data = []
    dump_data(pk)