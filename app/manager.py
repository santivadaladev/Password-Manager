from app.database import load_vault, save_vault
from app.crypto import encrypt_data, decrypt_data

class PasswordManager:
    def __init__(self, master_password):
        self.master_password = master_password

    def add_password(self, service, username, password):
        vault = load_vault()
        vault.append({
            "service": service,
            "username": username,
            "password": encrypt_data(password, self.master_password)
        })
        save_vault(vault)

    def get_passwords(self):
        vault = load_vault()
        return [{
            "service": i["service"],
            "username": i["username"],
            "password": decrypt_data(i["password"], self.master_password)
        } for i in vault]
