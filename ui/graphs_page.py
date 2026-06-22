from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QGridLayout
from PyQt5.QtCore import Qt, QTimer

from widgets import LineChart
from core.telemetry import Telemetry


class GraphsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.telemetry_source = Telemetry()

        self.temperature_history = []
        self.battery_history = []
        self.signal_history = []
        self.speed_history = []

        self.create_ui()
        self.start_live_data()


    def create_ui(self):

        layout = QVBoxLayout()
        layout.setSpacing(15)

        title = QLabel("📈 GRAFİKLER SAYFASI")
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

        grid = QGridLayout()
        grid.setSpacing(15)

        self.temperature_chart = LineChart("SICAKLIK / ZAMAN")
        self.battery_chart = LineChart("BATARYA / ZAMAN")
        self.signal_chart = LineChart("SİNYAL / ZAMAN")
        self.speed_chart = LineChart("HIZ / ZAMAN")

        grid.addWidget(self.temperature_chart, 0, 0)
        grid.addWidget(self.battery_chart, 0, 1)
        grid.addWidget(self.signal_chart, 1, 0)
        grid.addWidget(self.speed_chart, 1, 1)

        layout.addLayout(grid)

        self.setLayout(layout)


    def start_live_data(self):

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_graphs)
        self.timer.start(1000)


    def update_graphs(self):

        data = self.telemetry_source.get_data()

        self.temperature_history.append(data["temperature"])
        self.battery_history.append(data["battery"])
        self.signal_history.append(data["signal"])
        self.speed_history.append(data["speed"])

        histories = [
            self.temperature_history,
            self.battery_history,
            self.signal_history,
            self.speed_history
        ]

        for history in histories:
            if len(history) > 50:
                history.pop(0)

        self.temperature_chart.update_data(self.temperature_history)
        self.battery_chart.update_data(self.battery_history)
        self.signal_chart.update_data(self.signal_history)
        self.speed_chart.update_data(self.speed_history)