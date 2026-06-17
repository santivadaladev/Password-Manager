from cryptography.fernet import Fernet
import base64
import hashlib

def generate_key(master_password: str) -> bytes:
    digest = hashlib.sha256(master_password.encode()).digest()
    return base64.urlsafe_b64encode(digest)

def encrypt_data(data: str, master_password: str) -> str:
    return Fernet(generate_key(master_password)).encrypt(data.encode()).decode()

def decrypt_data(data: str, master_password: str) -> str:
    return Fernet(generate_key(master_password)).decrypt(data.encode()).decode()
