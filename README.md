<img width="980" height="106" alt="immagine" src="https://github.com/user-attachments/assets/ebf8e34f-9e2c-4433-876a-c757c9aae23a" /># 🔐 Secure Password Manager

A secure password manager developed in Python that allows users to store and manage credentials locally using encrypted storage.

This project was created to demonstrate secure software development practices, encryption fundamentals, and Python application architecture.

---

## 📖 Overview

Secure Password Manager is a command-line application that enables users to:

- Store credentials securely
- Encrypt passwords before saving them
- Retrieve and decrypt passwords using a master password
- Generate strong random passwords
- Manage a local encrypted password vault

The application uses modern cryptographic techniques to ensure that sensitive information is never stored in plain text.
<img width="980" height="106" alt="immagine" src="https://github.com/user-attachments/assets/8daca6ed-dd65-448b-aae7-c2f435a3a6e0" />

---

## ✨ Features

### Password Encryption

All passwords are encrypted before being written to disk.

### Master Password Protection

A master password is required to access stored credentials.

### Password Generator

Generate strong random passwords using:

- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

### Local Vault

Credentials are stored in a local encrypted vault file.

### Simple CLI Interface

Easy-to-use command line interface for managing passwords.

### Unit Testing

Includes automated tests to validate encryption and decryption functionality.

---

## 🏗️ Project Structure

```text
secure-password-manager/
│
├── app/
│   ├── crypto.py
│   ├── database.py
│   ├── manager.py
│   └── password_generator.py
│
├── data/
│   └── vault.json
│
├── tests/
│   └── test_crypto.py
│
├── main.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## ⚙️ Technologies Used

- Python 3.11+
- Cryptography
- JSON Storage
- Pytest

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/secure-password-manager.git

cd secure-password-manager
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

Example:

```text
Master Password: ********

=== Secure Password Manager ===

1. Add Password
2. View Passwords
3. Generate Password
4. Exit
```

---

## 🧪 Running Tests

Execute unit tests using:

```bash
pytest
```

---

## 🔒 Security Notes

Current implementation includes:

- Symmetric encryption using Fernet
- Password-derived encryption key
- No plaintext password storage
- Secure random password generation

This project is intended for educational and portfolio purposes.

For production environments additional security measures should be implemented, including:

- Argon2 password hashing
- Secure key derivation (PBKDF2/Argon2)
- Multi-factor authentication
- Encrypted database storage
- Audit logging

---

## 🎯 Learning Objectives

This project demonstrates:

- Applied Cryptography
- Secure Coding Practices
- Python Software Architecture
- Data Encryption
- Credential Management
- Unit Testing

---

## 🔮 Future Improvements

- SQLite encrypted storage
- FastAPI web interface
- Docker deployment
- Password strength checker
- Breached password detection
- Multi-user support
- Audit logging
- Backup and restore functionality

---

## 📜 Disclaimer

This project was developed for educational and portfolio purposes.

It should not be considered a production-ready password management solution without additional security hardening and professional security review.

---

## 👨‍💻 Author

Developed by Santi as part of a cybersecurity and secure software development portfolio.
