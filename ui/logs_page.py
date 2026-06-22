import os
import csv

from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QHBoxLayout
)

from PyQt5.QtCore import Qt


class LogsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.log_file = "data/telemetry_log.csv"

        self.create_ui()
        self.load_logs()


    def create_ui(self):

        layout = QVBoxLayout()
        layout.setSpacing(15)

        title = QLabel("💾 VERİ KAYITLARI")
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

        button_layout = QHBoxLayout()

        refresh_button = QPushButton("YENİLE")
        refresh_button.clicked.connect(self.load_logs)

        clear_button = QPushButton("KAYITLARI TEMİZLE")
        clear_button.clicked.connect(self.clear_logs)

        button_layout.addWidget(refresh_button)
        button_layout.addWidget(clear_button)

        layout.addLayout(button_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(10)
        self.table.setHorizontalHeaderLabels(
            [
                "Zaman",
                "Batarya",
                "Sıcaklık",
                "Sinyal",
                "CPU",
                "RAM",
                "Hız",
                "İrtifa",
                "Latitude",
                "Longitude"
            ]
        )

        self.table.setStyleSheet(
            """
            QTableWidget{
                background:#0f172a;
                color:white;
                border:1px solid #1e3a5f;
                border-radius:12px;
                gridline-color:#1e3a5f;
                font-size:13px;
            }

            QHeaderView::section{
                background:#020617;
                color:#38bdf8;
                padding:8px;
                border:1px solid #1e3a5f;
                font-weight:bold;
            }
            """
        )

        layout.addWidget(self.table)

        self.setLayout(layout)


    def load_logs(self):

        if not os.path.exists(self.log_file):
            self.table.setRowCount(0)
            return

        with open(self.log_file, "r", encoding="utf-8") as file:
            reader = list(csv.reader(file))

        if len(reader) <= 1:
            self.table.setRowCount(0)
            return

        rows = reader[1:]

        self.table.setRowCount(len(rows))

        for row_index, row_data in enumerate(rows):
            for col_index, value in enumerate(row_data):
                self.table.setItem(
                    row_index,
                    col_index,
                    QTableWidgetItem(value)
                )


    def clear_logs(self):

        os.makedirs("data", exist_ok=True)

        with open(self.log_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    "time",
                    "battery",
                    "temperature",
                    "signal",
                    "cpu",
                    "ram",
                    "speed",
                    "altitude",
                    "latitude",
                    "longitude"
                ]
            )

        self.load_logs()