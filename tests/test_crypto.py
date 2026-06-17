from app.crypto import encrypt_data, decrypt_data

def test_encryption():
    p = "Secret123"
    assert decrypt_data(encrypt_data(p, "master"), "master") == p
