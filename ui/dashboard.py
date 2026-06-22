from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel
)

from PyQt5.QtCore import Qt, QTimer, pyqtSignal

from widgets import (
    StatusCard,
    SatelliteMap,
    TelemetryBox,
    SystemStatusPanel,
    LineChart,
    OrientationWidget
)

from core.telemetry import Telemetry


class Dashboard(QWidget):

    telemetry_updated = pyqtSignal(dict)
    page_requested = pyqtSignal(str)

    def __init__(self):
        super().__init__()

        self.telemetry_source = Telemetry()
        self.temperature_history = []

        self.create_ui()
        self.start_live_data()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(12)

        title = QLabel("ANKA ZENITH-GM CANLI TELEMETRİ PANELİ")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:30px;
            font-weight:bold;
            padding:8px;
            """
        )

        main_layout.addWidget(title)

        status_layout = QHBoxLayout()
        status_layout.setSpacing(15)

        self.battery_card = StatusCard("BATARYA", "82%")
        self.signal_card = StatusCard("SİNYAL", "-62 dBm")
        self.temperature_card = StatusCard("SICAKLIK", "22 °C")
        self.mode_card = StatusCard("MOD", "AUTO")

        status_layout.addWidget(self.battery_card)
        status_layout.addWidget(self.signal_card)
        status_layout.addWidget(self.temperature_card)
        status_layout.addWidget(self.mode_card)

        main_layout.addLayout(status_layout)

        center_layout = QGridLayout()
        center_layout.setSpacing(15)

        self.map_widget = SatelliteMap()
        self.telemetry_box = TelemetryBox()
        self.orientation_widget = OrientationWidget()
        self.chart = LineChart("CANLI SICAKLIK VERİSİ")
        self.system_status = SystemStatusPanel()

        self.map_widget.setCursor(Qt.PointingHandCursor)
        self.telemetry_box.setCursor(Qt.PointingHandCursor)
        self.orientation_widget.setCursor(Qt.PointingHandCursor)
        self.chart.setCursor(Qt.PointingHandCursor)
        self.system_status.setCursor(Qt.PointingHandCursor)

        self.map_widget.mousePressEvent = lambda event: self.page_requested.emit("map")
        self.telemetry_box.mousePressEvent = lambda event: self.page_requested.emit("telemetry")
        self.orientation_widget.mousePressEvent = lambda event: self.page_requested.emit("graphs")
        self.chart.mousePressEvent = lambda event: self.page_requested.emit("graphs")
        self.system_status.mousePressEvent = lambda event: self.page_requested.emit("system")

        center_layout.addWidget(self.map_widget, 0, 0, 1, 2)
        center_layout.addWidget(self.telemetry_box, 0, 2)

        center_layout.addWidget(self.orientation_widget, 1, 0)
        center_layout.addWidget(self.chart, 1, 1, 1, 2)

        center_layout.addWidget(self.system_status, 2, 0, 1, 3)

        center_layout.setColumnStretch(0, 2)
        center_layout.setColumnStretch(1, 2)
        center_layout.setColumnStretch(2, 2)

        center_layout.setRowStretch(0, 4)
        center_layout.setRowStretch(1, 3)
        center_layout.setRowStretch(2, 1)

        main_layout.addLayout(center_layout)

        self.setLayout(main_layout)


    def start_live_data(self):

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_live_data)
        self.timer.start(1000)


    def update_live_data(self):

        data = self.telemetry_source.get_data()

        battery = data["battery"]
        temperature = data["temperature"]
        signal = data["signal"]
        altitude = data["altitude"]

        cpu = data["cpu"]
        ram = data["ram"]
        speed = data["speed"]

        latitude = data["latitude"]
        longitude = data["longitude"]

        roll = data["roll"]
        pitch = data["pitch"]
        yaw = data["yaw"]

        self.battery_card.update_value(f"{battery}%")
        self.signal_card.update_value(f"{signal} dBm")
        self.temperature_card.update_value(f"{temperature} °C")

        self.telemetry_box.update_data(
            cpu,
            ram,
            speed,
            altitude
        )

        self.map_widget.update_position(
            latitude,
            longitude,
            altitude,
            speed
        )

        self.orientation_widget.update_orientation(
            roll,
            pitch,
            yaw
        )

        self.temperature_history.append(temperature)

        if len(self.temperature_history) > 30:
            self.temperature_history.pop(0)

        self.chart.update_data(self.temperature_history)

        self.telemetry_updated.emit(data)