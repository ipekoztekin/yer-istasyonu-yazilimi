from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QFrame
)

from PyQt5.QtCore import Qt, QTimer

from widgets import SatelliteMap, StatusCard
from core.telemetry import Telemetry


class MapPage(QWidget):

    def __init__(self):
        super().__init__()

        self.telemetry_source = Telemetry()
        self.total_distance = 0
        self.last_latitude = None
        self.last_longitude = None

        self.create_ui()
        self.start_live_data()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("🌍 UYDU TAKİP VE YÖRÜNGE SAYFASI")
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

        content_layout = QHBoxLayout()
        content_layout.setSpacing(15)

        self.map_widget = SatelliteMap()
        self.map_widget.web_view.setMinimumHeight(650)

        content_layout.addWidget(self.map_widget, 3)

        right_panel = QFrame()
        right_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        right_layout = QVBoxLayout()
        right_layout.setSpacing(15)

        panel_title = QLabel("🛰 CANLI KONUM BİLGİLERİ")
        panel_title.setAlignment(Qt.AlignCenter)
        panel_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        right_layout.addWidget(panel_title)

        self.latitude_card = StatusCard("LATITUDE", "41.0082")
        self.longitude_card = StatusCard("LONGITUDE", "28.9784")
        self.altitude_card = StatusCard("İRTİFA", "540 km")
        self.speed_card = StatusCard("HIZ", "7.6 km/s")

        right_layout.addWidget(self.latitude_card)
        right_layout.addWidget(self.longitude_card)
        right_layout.addWidget(self.altitude_card)
        right_layout.addWidget(self.speed_card)

        self.route_info = QLabel(
            """
ROTA BİLGİSİ

Geçmiş İz Noktası:
0

Tahmini Geçiş:
Aktif takip

Yer İstasyonu:
İstanbul
            """
        )

        self.route_info.setStyleSheet(
            """
            color:#e2e8f0;
            background:#020617;
            border:1px solid #1e3a5f;
            border-radius:12px;
            padding:14px;
            font-size:14px;
            """
        )

        right_layout.addWidget(self.route_info)

        right_panel.setLayout(right_layout)

        content_layout.addWidget(right_panel, 1)

        main_layout.addLayout(content_layout)

        self.setLayout(main_layout)


    def start_live_data(self):

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_map)
        self.timer.start(1000)


    def update_map(self):

        data = self.telemetry_source.get_data()

        latitude = data["latitude"]
        longitude = data["longitude"]
        altitude = data["altitude"]
        speed = data["speed"]

        self.map_widget.update_position(
            latitude,
            longitude,
            altitude,
            speed
        )

        self.latitude_card.update_value(str(latitude))
        self.longitude_card.update_value(str(longitude))
        self.altitude_card.update_value(f"{altitude} km")
        self.speed_card.update_value(f"{speed} km/s")

        history_count = len(self.map_widget.position_history) if hasattr(
            self.map_widget,
            "position_history"
        ) else 0

        self.route_info.setText(
            f"""
ROTA BİLGİSİ

Geçmiş İz Noktası:
{history_count}

Tahmini Geçiş:
Aktif takip

Yer İstasyonu:
İstanbul

Takip Modu:
Uydu Merkezli
            """
        )