from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QListWidget,
    QListWidgetItem,
    QGridLayout,
    QProgressBar,
    QPushButton
)

from PyQt5.QtCore import Qt, pyqtSignal


class AlarmPage(QWidget):

    device_toggle_requested = pyqtSignal(str, bool)

    def __init__(self):
        super().__init__()

        self.health_bars = {}
        self.health_buttons = {}
        self.health_name_labels = {}

        self.device_enabled = {
            "gps": True,
            "mpu": True,
            "pressure": True,
            "battery_module": True,
            "communication": True
        }

        self.create_ui()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("⚠ ARAYÜZ ALARM SİSTEMİ / ARAS")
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

        top_content = QHBoxLayout()
        top_content.setSpacing(15)

        self.active_alarm_panel = QFrame()
        self.active_alarm_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        active_layout = QVBoxLayout()

        active_title = QLabel("AKTİF ALARM DURUMU")
        active_title.setAlignment(Qt.AlignCenter)
        active_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        self.active_alarm = QLabel("✅ Şu anda doğrulanmış kritik alarm yok")
        self.active_alarm.setAlignment(Qt.AlignCenter)
        self.active_alarm.setStyleSheet(
            """
            color:#22c55e;
            font-size:22px;
            font-weight:bold;
            padding:30px;
            """
        )

        self.watchdog_status = QLabel("🟢 Watchdog aktif - Telemetri akışı normal")
        self.watchdog_status.setAlignment(Qt.AlignCenter)
        self.watchdog_status.setStyleSheet(
            """
            color:#22c55e;
            font-size:15px;
            font-weight:bold;
            padding:10px;
            """
        )

        active_layout.addWidget(active_title)
        active_layout.addWidget(self.active_alarm)
        active_layout.addWidget(self.watchdog_status)

        self.active_alarm_panel.setLayout(active_layout)

        self.alarm_list = QListWidget()
        self.alarm_list.setStyleSheet(
            """
            QListWidget{
                background:#0f172a;
                color:white;
                border:1px solid #1e3a5f;
                border-radius:15px;
                padding:10px;
                font-size:15px;
            }

            QListWidget::item{
                padding:8px;
            }
            """
        )

        self.alarm_list.addItem(
            QListWidgetItem("🟢 Sistem başlatıldı - ARAS watchdog aktif")
        )

        top_content.addWidget(self.active_alarm_panel)
        top_content.addWidget(self.alarm_list)

        main_layout.addLayout(top_content)

        self.health_panel = QFrame()
        self.health_panel.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )

        health_layout = QVBoxLayout()

        health_title = QLabel("🧩 DEVRE ELEMANLARI SAĞLIK DURUMU")
        health_title.setAlignment(Qt.AlignCenter)
        health_title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        hint = QLabel("Detay için sağlık barının, cihaz adının veya butonun üzerine gel.")
        hint.setAlignment(Qt.AlignCenter)
        hint.setStyleSheet(
            """
            color:#94a3b8;
            font-size:13px;
            padding-bottom:6px;
            """
        )

        health_layout.addWidget(health_title)
        health_layout.addWidget(hint)

        grid = QGridLayout()
        grid.setSpacing(12)

        components = [
            ("gps", "gps_health", "GPS Sağlığı"),
            ("mpu", "mpu_health", "MPU Sağlığı"),
            ("pressure", "pressure_health", "Basınç Sensörü"),
            ("battery_module", "battery_module_health", "Batarya Modülü"),
            ("communication", "communication_health", "Haberleşme Modülü")
        ]

        for row, (device_key, health_key, label_text) in enumerate(components):

            name = QLabel(label_text)
            name.setStyleSheet(
                """
                color:#94a3b8;
                font-size:15px;
                font-weight:bold;
                """
            )

            bar = QProgressBar()
            bar.setRange(0, 100)
            bar.setValue(100)
            bar.setTextVisible(True)
            bar.setFormat("%p%")
            bar.setStyleSheet(self.progress_style("#22c55e"))
            bar.setToolTip("Sağlık bilgisi bekleniyor.")

            button = QPushButton("DEVRE DIŞI BIRAK")
            button.setFixedHeight(34)
            button.clicked.connect(
                lambda checked, key=device_key: self.toggle_device(key)
            )

            self.health_bars[health_key] = bar
            self.health_buttons[device_key] = button
            self.health_name_labels[health_key] = name

            grid.addWidget(name, row, 0)
            grid.addWidget(bar, row, 1)
            grid.addWidget(button, row, 2)

        health_layout.addLayout(grid)
        self.health_panel.setLayout(health_layout)

        main_layout.addWidget(self.health_panel)

        self.setLayout(main_layout)


    def progress_style(self, color):

        return f"""
        QProgressBar{{
            background:#020617;
            color:white;
            border:1px solid #1e3a5f;
            border-radius:8px;
            height:24px;
            text-align:center;
            font-weight:bold;
        }}

        QProgressBar::chunk{{
            background:{color};
            border-radius:8px;
        }}
        """


    def add_alarm(self, message, level="warning"):

        if level == "critical":
            icon = "🔴"
            color = "#ef4444"
            title = "KRİTİK ALARM"
        elif level == "warning":
            icon = "🟠"
            color = "#f97316"
            title = "UYARI"
        else:
            icon = "🟢"
            color = "#22c55e"
            title = "NORMAL"

        self.active_alarm.setText(
            f"{icon} {title}\n\n{message}"
        )

        self.active_alarm.setStyleSheet(
            f"""
            color:{color};
            font-size:22px;
            font-weight:bold;
            padding:30px;
            """
        )

        self.alarm_list.insertItem(
            0,
            QListWidgetItem(f"{icon} {message}")
        )


    def update_watchdog_status(self, elapsed_seconds):

        if elapsed_seconds <= 3:
            text = f"🟢 Watchdog aktif - Son telemetri {elapsed_seconds:.1f} sn önce"
            color = "#22c55e"
        elif elapsed_seconds <= 5:
            text = f"🟠 Watchdog uyarısı - Telemetri gecikmesi {elapsed_seconds:.1f} sn"
            color = "#f97316"
        else:
            text = f"🔴 Watchdog kritik - Telemetri kesintisi {elapsed_seconds:.1f} sn"
            color = "#ef4444"

        self.watchdog_status.setText(text)
        self.watchdog_status.setStyleSheet(
            f"""
            color:{color};
            font-size:15px;
            font-weight:bold;
            padding:10px;
            """
        )


    def update_health_status(self, data):

        health_keys = [
            "gps_health",
            "mpu_health",
            "pressure_health",
            "battery_module_health",
            "communication_health"
        ]

        for key in health_keys:

            health = data.get(key)

            if not health:
                continue

            score = health["score"]
            status = health["status"]
            reasons = health["reasons"]

            bar = self.health_bars.get(key)
            name_label = self.health_name_labels.get(key)

            if not bar:
                continue

            bar.setValue(score)

            tooltip = (
                f"Sağlık Skoru: %{score}\n"
                f"Durum: {status.upper()}\n\n"
                "Sebep / Açıklama:\n"
            )

            tooltip += "\n".join(
                f"- {reason}" for reason in reasons
            )

            bar.setToolTip(tooltip)

            if name_label:
                name_label.setToolTip(tooltip)

            if status == "disabled":
                color = "#64748b"
                bar.setFormat("PASİF")
            elif score >= 80:
                color = "#22c55e"
                bar.setFormat("%p% SAĞLIKLI")
            elif score >= 50:
                color = "#f97316"
                bar.setFormat("%p% UYARI")
            else:
                color = "#ef4444"
                bar.setFormat("%p% KRİTİK")

            bar.setStyleSheet(
                self.progress_style(color)
            )

            device_key = self.health_key_to_device_key(key)
            button = self.health_buttons.get(device_key)

            if button:
                button.setToolTip(tooltip)


    def health_key_to_device_key(self, health_key):

        mapping = {
            "gps_health": "gps",
            "mpu_health": "mpu",
            "pressure_health": "pressure",
            "battery_module_health": "battery_module",
            "communication_health": "communication"
        }

        return mapping.get(health_key)


    def toggle_device(self, device_key):

        self.device_enabled[device_key] = not self.device_enabled[device_key]

        enabled = self.device_enabled[device_key]
        button = self.health_buttons[device_key]

        if enabled:
            button.setText("DEVRE DIŞI BIRAK")
        else:
            button.setText("AKTİF ET")

        self.device_toggle_requested.emit(
            device_key,
            enabled
        )