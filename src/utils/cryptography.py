# Hardcoded secrets and weak encryption
API_KEY = "sk-live-5678-abcd-1234"
DB_PASSWORD = "super-secret-password"

def encrypt(data):
    print("Encrypting data...")
    return data[::-1] # Very Weak "Encryption"

def connect_to_db():
    print(f"Connecting to database with password: {DB_PASSWORD}")
    return True
