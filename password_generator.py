import string, secrets
import ui

def generate_password():
    ui.clear()
    char_type = ""
    print("""------------------
Choose the character types to include:

[1] Lowercase letters (a-z)
[2] Uppercase letters (A-Z)
[3] Numbers (0-9)
[4] Special characters (!@#$...)

------------------""")
    x = input("Enter your choices (e.g. 1 2 3 4): ")
    choices = set(x.replace(" ", ""))
    for char in choices:
        if char == "1":
            char_type += string.ascii_lowercase
        elif char == "2":
            char_type += string.ascii_uppercase
        elif char == "3":
            char_type += string.digits
        elif char == "4":
            char_type += string.punctuation
        else:
            ui.clear()
            print("------------------\nInvalid input.\nTry again.\n------------------")
            ui.pause()
            return
    if not char_type:
        ui.clear()
        print("------------------\nPlease select at least one character type.\n------------------")
        ui.pause()
        return
    ui.clear()
    length = input("Specify the password length: ")
    if length.isdigit() and int(length) > 0:
        ui.clear()
        password = "".join(secrets.choice(char_type) for _ in range(int(length)))
        return password
    else:
        ui.clear()
        print("------------------\nInvalid input.\nTry again.\n------------------")
        ui.pause()
        return