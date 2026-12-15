from PyQt5 import QtCore, QtWidgets


class Ui_MainWindow(object):
    """Minimal ECC interface matching the widget names used by ecc_cipher.py."""

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(700, 520)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        layout = QtWidgets.QVBoxLayout(self.centralwidget)

        title = QtWidgets.QLabel("ECC Digital Signature")
        title.setAlignment(QtCore.Qt.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        self.btn_gen_keys = QtWidgets.QPushButton("Generate Keys")
        layout.addWidget(self.btn_gen_keys)

        layout.addWidget(QtWidgets.QLabel("Message"))
        self.txt_info = QtWidgets.QTextEdit()
        layout.addWidget(self.txt_info)

        buttons = QtWidgets.QHBoxLayout()
        self.btn_sign = QtWidgets.QPushButton("Sign")
        self.btn_verify = QtWidgets.QPushButton("Verify")
        buttons.addWidget(self.btn_sign)
        buttons.addWidget(self.btn_verify)
        layout.addLayout(buttons)

        layout.addWidget(QtWidgets.QLabel("Signature"))
        self.txt_sign = QtWidgets.QTextEdit()
        layout.addWidget(self.txt_sign)

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle("ECC Digital Signature")
