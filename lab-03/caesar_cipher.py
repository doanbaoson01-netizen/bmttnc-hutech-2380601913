import sys
import requests
from PyQt5 import QtWidgets
from ui.caesar import Ui_MainWindow


class MyApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.call_api_encrypt)
        self.ui.pushButton_2.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/encrypt"
        payload = {
            "plain_text": self.ui.plainTextEdit.toPlainText(),
            "key": self.ui.lineEdit.text(),
        }
        try:
            r = requests.post(url, json=payload)
            if r.status_code == 200:
                self.ui.textEdit.setText(r.json()["encrypted_message"])
            else:
                print("Error:", r.text)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/decrypt"
        payload = {
            "cipher_text": self.ui.textEdit.toPlainText(),
            "key": self.ui.lineEdit.text(),
        }
        try:
            r = requests.post(url, json=payload)
            if r.status_code == 200:
                self.ui.plainTextEdit.setPlainText(r.json()["decrypted_message"])
            else:
                print("Error:", r.text)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())