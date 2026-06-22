from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QFrame
)

from PyQt5.QtCore import Qt, QTimer

from core.telemetry import Telemetry
from widgets import StatusCard

import json
from datetime import datetime


class TelemetryPage(QWidget):

    def __init__(self):
        super().__init__()

        self.telemetry_source = Telemetry()
        self.packet_id = 0

        self.create_ui()
        self.start_live_data()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("📡 TELEMETRİ DETAY SAYFASI")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:28px;
            font-weight:bold;
            padding:10px;
            """
        )

        main_layout.addWidget(title)

        card_layout = QHBoxLayout()
        card_layout.setSpacing(15)

        self.packet_card = StatusCard("PAKET ID", "0")
        self.time_card = StatusCard("ZAMAN", "--:--:--")
        self.status_card = StatusCard("PAKET DURUMU", "OK")
        self.mode_card = StatusCard("VERİ MODU", "LIVE")

        card_layout.addWidget(self.packet_card)
        card_layout.addWidget(self.time_card)
        card_layout.addWidget(self.status_card)
        card_layout.addWidget(self.mode_card)

        main_layout.addLayout(card_layout)

        content_layout = QHBoxLayout()
        content_layout.setSpacing(15)

        table_panel = QFrame()
        table_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        table_layout = QVBoxLayout()

        table_title = QLabel("CANLI TELEMETRİ PARAMETRELERİ")
        table_title.setAlignment(Qt.AlignCenter)
        table_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:18px;
            font-weight:bold;
            padding:8px;
            """
        )

        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(
            ["PARAMETRE", "DEĞER", "BİRİM"]
        )

        self.table.setStyleSheet(
            """
            QTableWidget{
                background:#020617;
                color:white;
                border:1px solid #1e3a5f;
                border-radius:12px;
                gridline-color:#1e3a5f;
                font-size:14px;
            }

            QHeaderView::section{
                background:#0f172a;
                color:#38bdf8;
                padding:8px;
                border:1px solid #1e3a5f;
                font-weight:bold;
            }
            """
        )

        table_layout.addWidget(table_title)
        table_layout.addWidget(self.table)

        table_panel.setLayout(table_layout)

        raw_panel = QFrame()
        raw_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        raw_layout = QVBoxLayout()

        raw_title = QLabel("HAM TELEMETRİ PAKETİ")
        raw_title.setAlignment(Qt.AlignCenter)
        raw_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:18px;
            font-weight:bold;
            padding:8px;
            """
        )

        self.raw_packet = QTextEdit()
        self.raw_packet.setReadOnly(True)
        self.raw_packet.setStyleSheet(
            """
            QTextEdit{
                background:#020617;
                color:#e2e8f0;
                border:1px solid #1e3a5f;
                border-radius:12px;
                padding:10px;
                font-size:13px;
            }
            """
        )

        raw_layout.addWidget(raw_title)
        raw_layout.addWidget(self.raw_packet)

        raw_panel.setLayout(raw_layout)

        content_layout.addWidget(table_panel, 2)
        content_layout.addWidget(raw_panel, 1)

        main_layout.addLayout(content_layout)

        self.setLayout(main_layout)


    def start_live_data(self):

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_data)
        self.timer.start(1000)


    def update_data(self):

        self.packet_id += 1

        data = self.telemetry_source.get_data()
        now = datetime.now().strftime("%H:%M:%S")

        self.packet_card.update_value(str(self.packet_id))
        self.time_card.update_value(now)
        self.status_card.update_value("OK")
        self.mode_card.update_value("LIVE")

        rows = [
            ("Batarya", data["battery"], "%"),
            ("Sıcaklık", data["temperature"], "°C"),
            ("Sinyal", data["signal"], "dBm"),
            ("İrtifa", data["altitude"], "km"),
            ("Hız", data["speed"], "km/s"),
            ("CPU", data["cpu"], "%"),
            ("RAM", data["ram"], "%"),
            ("Latitude", data["latitude"], "deg"),
            ("Longitude", data["longitude"], "deg"),
        ]

        self.table.setRowCount(len(rows))

        for row, (parameter, value, unit) in enumerate(rows):
            self.table.setItem(row, 0, QTableWidgetItem(str(parameter)))
            self.table.setItem(row, 1, QTableWidgetItem(str(value)))
            self.table.setItem(row, 2, QTableWidgetItem(str(unit)))

        self.raw_packet.setText(
            json.dumps(
                data,
                indent=4,
                ensure_ascii=False
            )
        )