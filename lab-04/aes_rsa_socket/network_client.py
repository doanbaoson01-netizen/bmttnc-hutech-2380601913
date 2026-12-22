import socket
import threading
import struct

from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad


class NetworkClient:
    def __init__(self):
        self.client_socket = None
        self.aes_key = None
        self.connected = False

    def encrypt_message(self, message):
        if self.aes_key is None:
            raise Exception("AES key has not been initialized")
        
        cipher = AES.new(self.aes_key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(
            pad(message.encode(), AES.block_size)
        )
        return cipher.iv + ciphertext

    def decrypt_message(self, encrypted_message):
        if self.aes_key is None:
            raise Exception("AES key has not been initialized")
        
        iv = encrypted_message[:AES.block_size]
        ciphertext = encrypted_message[AES.block_size:]

        cipher = AES.new(self.aes_key, AES.MODE_CBC, iv)
        decrypted = unpad(
            cipher.decrypt(ciphertext),
            AES.block_size
        )

        return decrypted.decode()

    def connect(self, ip, port):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((ip, int(port)))

        # Generate client's RSA key pair
        client_key = RSA.generate(2048)

        # Receive server's public key
        server_public_key = RSA.import_key(
            self.client_socket.recv(2048)
        )

        # Send client's public key
        self.client_socket.sendall(
            client_key.publickey().export_key(format='PEM')
        )   

        # Receive encrypted AES key
        encrypted_aes_key = self.client_socket.recv(2048)

        # Decrypt AES key using client's private key
        cipher_rsa = PKCS1_OAEP.new(client_key)
        self.aes_key = cipher_rsa.decrypt(encrypted_aes_key)

        self.connected = True

    def send_message(self, message):
        if not self.connected:
            raise Exception("Not connected to server")

        encrypted_message = self.encrypt_message(message)
        self.send_packet(encrypted_message)

    def receive_messages(self, on_message):
        while self.connected:
            try:
                encrypted_message = self.receive_packet()

                if not encrypted_message:
                    break

                message = self.decrypt_message(encrypted_message)
                on_message(message)

            except (OSError, ValueError) as error:
                print("Receive error:", error)
                break

        self.connected = False

    def start_receiving(self, on_message):
        receive_thread = threading.Thread(
            target=self.receive_messages,
            args=(on_message,),
            daemon=True
        )
        receive_thread.start()

    def disconnect(self):
        self.connected = False

        if self.client_socket is not None:
            try:
                self.client_socket.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

            self.client_socket.close()
            self.client_socket = None

        self.aes_key = None

    def send_packet(self, data):
        length = struct.pack("!I", len(data))
        self.client_socket.sendall(length + data)


    def receive_packet(self):
        def receive_exactly(size):
            data = b""

            while len(data) < size:
                chunk = self.client_socket.recv(size - len(data))

                if not chunk:
                    raise ConnectionError("Connection closed")

                data += chunk

            return data

        length_data = receive_exactly(4)
        message_length = struct.unpack("!I", length_data)[0]

        return receive_exactly(message_length)