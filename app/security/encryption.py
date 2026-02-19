import os
from cryptography.fernet import Fernet
from dotenv import load_dotenv


class EncryptionService:
    """
    Responsible for encrypting and decrypting sensitive data.
    """

    def __init__(self):
        load_dotenv()

        secret_key = os.getenv("SECRET_KEY")

        if not secret_key:
            raise ValueError("SECRET_KEY not found in environment variables.")

        self.fernet = Fernet(secret_key.encode())

    def encrypt(self, data: str) -> str:
        """
        Encrypt string data.
        """
        encrypted = self.fernet.encrypt(data.encode())
        return encrypted.decode()

    def decrypt(self, encrypted_data: str) -> str:
        """
        Decrypt encrypted string data.
        """
        decrypted = self.fernet.decrypt(encrypted_data.encode())
        return decrypted.decode()
