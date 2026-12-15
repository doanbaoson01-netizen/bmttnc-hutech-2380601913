import os
import ecdsa

class ECCCipher:
    KEY_DIR = os.path.join("cipher", "ecc", "keys")
    PRIVATE_KEY_PATH = os.path.join(KEY_DIR, "privateKey.pem")
    PUBLIC_KEY_PATH = os.path.join(KEY_DIR, "publicKey.pem")

    def __init__(self):
        os.makedirs(self.KEY_DIR, exist_ok=True)

    def generate_keys(self):
        signing_key = ecdsa.SigningKey.generate()
        verifying_key = signing_key.get_verifying_key()
        with open(self.PRIVATE_KEY_PATH, "wb") as f:
            f.write(signing_key.to_pem())
        with open(self.PUBLIC_KEY_PATH, "wb") as f:
            f.write(verifying_key.to_pem())

    def load_keys(self):
        with open(self.PRIVATE_KEY_PATH, "rb") as f:
            signing_key = ecdsa.SigningKey.from_pem(f.read())
        with open(self.PUBLIC_KEY_PATH, "rb") as f:
            verifying_key = ecdsa.VerifyingKey.from_pem(f.read())
        return signing_key, verifying_key

    def sign(self, message, key):
        return key.sign(message.encode("ascii"))

    def verify(self, message, signature, key):
        try:
            return key.verify(signature, message.encode("ascii"))
        except ecdsa.BadSignatureError:
            return False
