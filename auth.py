import os
import sys
import json
import base64
import hashlib
from getpass import getpass
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import config, ui

def master():
    if not config.AUTH_PATH.exists():

        master_password = getpass("Enter your master password: ")

        if not master_password:
            print("Password cannot be empty.")
            sys.exit()

        confirm_master_password = getpass("Confirm your master password: ")
        ui.clear()

        if master_password != confirm_master_password:
            print("------------------\nPasswords do not match.\nPlease restart the program and try again.\n------------------")
            sys.exit()

        salt = os.urandom(16)

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            salt=salt,
            length=32,
            iterations=config.KDF_ITERATIONS
        )

        derived_key = kdf.derive(master_password.encode("utf-8"))
        verification = hashlib.sha256(derived_key).hexdigest()

        record = {
            "salt": salt.hex(),
            "verification" : verification
        }
        with open(config.AUTH_PATH, "w", encoding="utf-8") as f:
            json.dump(record, f, indent=4, ensure_ascii=False)


    else:
        try:
            with open(config.AUTH_PATH, "r", encoding="utf-8") as f:
                record = json.load(f)

            salt = bytes.fromhex(record["salt"])
            verification = record["verification"]

        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            print("The auth.json is corrupted.")
            sys.exit()

        master_password = getpass("Enter your master password: ")

        ui.clear()

        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            salt=salt,
            length=32,
            iterations=config.KDF_ITERATIONS
        )

        derived_key = kdf.derive(master_password.encode("utf-8"))

        if hashlib.sha256(derived_key).hexdigest() != verification:
            print("------------------\nMaster password is incorrect.\nPlease restart the program and try again.\n------------------")
            sys.exit()

    return base64.urlsafe_b64encode(derived_key)