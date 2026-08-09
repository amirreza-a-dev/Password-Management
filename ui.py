import os, sys

def clear():
    os.system("cls" if os.name=="nt" else "clear")

def pause():
    input("Press Enter to continue...")
    clear()

def exit():
    input("Press Enter to exit...")
    clear()
    sys.exit()

def get_info():
    website = input("Website / Application: ")
    username = input("Username: ")

    return website, username