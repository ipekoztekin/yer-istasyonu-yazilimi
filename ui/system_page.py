from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QFrame,
    QProgressBar
)

from PyQt5.QtCore import Qt, QTimer

from core.telemetry import Telemetry


class SystemPage(QWidget):

    def __init__(self):
        super().__init__()

        self.telemetry_source = Telemetry()

        self.create_ui()
        self.start_live_data()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("⚙ SİSTEM DURUMU")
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

        grid = QGridLayout()
        grid.setSpacing(15)

        self.cpu_bar = self.create_bar("CPU KULLANIMI")
        self.ram_bar = self.create_bar("RAM KULLANIMI")
        self.disk_bar = self.create_bar("DİSK KULLANIMI")
        self.network_bar = self.create_bar("AĞ BAĞLANTISI")

        grid.addWidget(self.cpu_bar["frame"], 0, 0)
        grid.addWidget(self.ram_bar["frame"], 0, 1)
        grid.addWidget(self.disk_bar["frame"], 1, 0)
        grid.addWidget(self.network_bar["frame"], 1, 1)

        main_layout.addLayout(grid)

        service_panel = QFrame()
        service_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        service_layout = QVBoxLayout()

        service_title = QLabel("ÇALIŞAN SERVİSLER")
        service_title.setAlignment(Qt.AlignCenter)
        service_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        service_layout.addWidget(service_title)

        services = [
            "🟢 Telemetri Servisi Aktif",
            "🟢 Harita Takip Servisi Aktif",
            "🟢 ARAS Alarm Servisi Aktif",
            "🟢 Komut Merkezi Hazır",
            "🟢 Veri Kayıt Servisi Beklemede"
        ]

        for service in services:
            label = QLabel(service)
            label.setStyleSheet(
                """
                color:#e2e8f0;
                font-size:16px;
                padding:8px;
                border:1px solid #1e3a5f;
                border-radius:10px;
                """
            )
            service_layout.addWidget(label)

        service_panel.setLayout(service_layout)

        main_layout.addWidget(service_panel)

        self.setLayout(main_layout)


    def create_bar(self, title_text):

        frame = QFrame()
        frame.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        layout = QVBoxLayout()

        title = QLabel(title_text)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:18px;
            font-weight:bold;
            padding:8px;
            """
        )

        bar = QProgressBar()
        bar.setRange(0, 100)
        bar.setValue(0)
        bar.setFormat("%p%")
        bar.setStyleSheet(self.progress_style("#22c55e"))

        layout.addWidget(title)
        layout.addWidget(bar)

        frame.setLayout(layout)

        return {
            "frame": frame,
            "bar": bar
        }


    def progress_style(self, color):

        return f"""
        QProgressBar{{
            background:#020617;
            color:white;
            border:1px solid #1e3a5f;
            border-radius:8px;
            height:26px;
            text-align:center;
            font-weight:bold;
        }}

        QProgressBar::chunk{{
            background:{color};
            border-radius:8px;
        }}
        """


    def set_bar_value(self, item, value):

        bar = item["bar"]
        bar.setValue(value)

        if value >= 85:
            color = "#ef4444"
        elif value >= 65:
            color = "#f97316"
        else:
            color = "#22c55e"

        bar.setStyleSheet(self.progress_style(color))


    def start_live_data(self):

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_system)
        self.timer.start(1000)


    def update_system(self):

        data = self.telemetry_source.get_data()

        self.set_bar_value(self.cpu_bar, data["cpu"])
        self.set_bar_value(self.ram_bar, data["ram"])
        self.set_bar_value(self.disk_bar, 42)
        self.set_bar_value(self.network_bar, 96)