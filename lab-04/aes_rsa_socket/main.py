import sys
from PyQt5 import QtWidgets
from ui.chat import Ui_MainWindow
from network_client import NetworkClient
from PyQt5 import QtWidgets, QtCore


class MainWindow(QtWidgets.QMainWindow):
    message_received = QtCore.pyqtSignal(str)
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.client = NetworkClient()
        self.ui.btnConnect.clicked.connect(self.connect_to_server)
        self.ui.btnSend.clicked.connect(self.send_message)
        self.message_received.connect(self.display_message)

    def connect_to_server(self):
        print("1. Connect button clicked", flush=True)

        ip = self.ui.inputIP.text()
        port = self.ui.inputPort.text()

        try:
            print("2. Starting connection...", flush=True)

            self.client.connect(ip, port)
            self.client.start_receiving(self.message_received.emit)

            print("3. Connection and handshake completed", flush=True)

            self.ui.labelStatus.setText("Connected")

        except Exception as e:
            print("Connection error:", e, flush=True)

    def send_message(self):
        message = self.ui.inputMessage.text()

        if message:
            self.client.send_message(message)
            self.ui.chatDisplay.append(f"You: {message}")
            self.ui.inputMessage.clear()

    def display_message(self, message):
        self.ui.chatDisplay.append(f"Other: {message}")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())