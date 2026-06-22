from PyQt5.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QGridLayout
)

from PyQt5.QtCore import Qt


class TelemetryBox(QFrame):

    def __init__(self):
        super().__init__()

        self.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border-radius:15px;
                border:1px solid #1e3a5f;
            }

            QLabel{
                color:white;
            }
            """
        )

        main_layout = QVBoxLayout()

        title = QLabel("📡 CANLI TELEMETRİ")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        main_layout.addWidget(title)

        grid = QGridLayout()
        grid.setSpacing(12)

        self.cpu_value = QLabel("42%")
        self.ram_value = QLabel("35%")
        self.speed_value = QLabel("7.6 km/s")
        self.altitude_value = QLabel("540 km")

        self.add_row(grid, 0, "CPU", self.cpu_value)
        self.add_row(grid, 1, "RAM", self.ram_value)
        self.add_row(grid, 2, "HIZ", self.speed_value)
        self.add_row(grid, 3, "İRTİFA", self.altitude_value)

        main_layout.addLayout(grid)

        self.setLayout(main_layout)


    def add_row(self, grid, row, label_text, value_label):

        label = QLabel(label_text)

        label.setStyleSheet(
            """
            color:#94a3b8;
            font-size:15px;
            font-weight:bold;
            """
        )

        value_label.setAlignment(Qt.AlignRight)

        value_label.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            """
        )

        grid.addWidget(label, row, 0)
        grid.addWidget(value_label, row, 1)


    def update_data(self, cpu, ram, speed, altitude):

        self.cpu_value.setText(f"{cpu}%")
        self.ram_value.setText(f"{ram}%")
        self.speed_value.setText(f"{speed} km/s")
        self.altitude_value.setText(f"{altitude} km")

        self.set_value_color(self.cpu_value, cpu)
        self.set_value_color(self.ram_value, ram)


    def set_value_color(self, label, value):

        if value >= 80:
            color = "#ef4444"
        elif value >= 60:
            color = "#f97316"
        else:
            color = "#38bdf8"

        label.setStyleSheet(
            f"""
            color:{color};
            font-size:20px;
            font-weight:bold;
            """
        )