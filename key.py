from cryptography.fernet import Fernet
from auth import master

def get_key():
    return Fernet(master())
