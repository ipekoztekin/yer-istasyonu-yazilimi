from PyQt5.QtWidgets import QWidget, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt


class SideBar(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(240)

        self.layout = QVBoxLayout()

        self.layout.setAlignment(Qt.AlignTop)


        self.buttons = []

        menu_items = [
            "🛰 Dashboard",
            "📡 Telemetri",
            "🌍 Harita",
            "📈 Grafikler",
            "🚀 Komut Merkezi",
            "⚠ Alarm Sistemi",
            "💾 Veri Kayıtları",
            "⚙ Sistem",
            "🔧 Ayarlar"
        ]


        for item in menu_items:

            button = QPushButton(item)

            button.setFixedHeight(45)

            self.buttons.append(button)

            self.layout.addWidget(button)


        self.setLayout(self.layout)