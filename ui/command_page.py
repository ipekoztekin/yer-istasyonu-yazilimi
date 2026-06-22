from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QTextEdit,
    QLineEdit
)

from PyQt5.QtCore import Qt
from datetime import datetime


class CommandPage(QWidget):

    def __init__(self):
        super().__init__()

        self.create_ui()


    def create_ui(self):

        layout = QVBoxLayout()
        layout.setSpacing(15)

        title = QLabel("🚀 KOMUT MERKEZİ")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:28px;
            font-weight:bold;
            padding:10px;
            """
        )

        layout.addWidget(title)

        quick_layout = QHBoxLayout()
        quick_layout.setSpacing(12)

        commands = [
            "PING",
            "GPS_RESET",
            "MPU_CALIBRATE",
            "REQUEST_TELEMETRY",
            "SAFE_MODE",
            "REBOOT_SYSTEM"
        ]

        for command in commands:
            button = QPushButton(command)
            button.setFixedHeight(45)
            button.clicked.connect(
                lambda checked, cmd=command: self.send_command(cmd)
            )
            quick_layout.addWidget(button)

        layout.addLayout(quick_layout)

        self.manual_input = QLineEdit()
        self.manual_input.setPlaceholderText("Manuel komut giriniz...")
        self.manual_input.setStyleSheet(
            """
            QLineEdit{
                background:#0f172a;
                color:white;
                border:1px solid #1e3a5f;
                border-radius:10px;
                padding:10px;
                font-size:15px;
            }
            """
        )

        send_button = QPushButton("KOMUT GÖNDER")
        send_button.setFixedHeight(45)
        send_button.clicked.connect(self.send_manual_command)

        layout.addWidget(self.manual_input)
        layout.addWidget(send_button)

        self.log = QTextEdit()
        self.log.setReadOnly(True)
        self.log.setStyleSheet(
            """
            QTextEdit{
                background:#020617;
                color:#e2e8f0;
                border:1px solid #1e3a5f;
                border-radius:12px;
                padding:10px;
                font-size:14px;
            }
            """
        )

        layout.addWidget(self.log)

        self.setLayout(layout)


    def send_manual_command(self):

        command = self.manual_input.text().strip()

        if command:
            self.send_command(command)
            self.manual_input.clear()


    def send_command(self, command):

        time = datetime.now().strftime("%H:%M:%S")

        self.log.insertPlainText(
            f"[{time}] KOMUT GÖNDERİLDİ: {command}\n"
        )

        self.log.insertPlainText(
            f"[{time}] DURUM: Simülasyon ortamında komut kuyruğuna alındı.\n\n"
        )