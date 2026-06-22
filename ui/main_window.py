import os
import csv
import time
from datetime import datetime

from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QStackedWidget,
    QMessageBox,
    QApplication
)

from PyQt5.QtCore import QTimer

from widgets.sidebar import SideBar

from ui.dashboard import Dashboard
from ui.telemetry_page import TelemetryPage
from ui.map_page import MapPage
from ui.graphs_page import GraphsPage
from ui.command_page import CommandPage
from ui.alarm_page import AlarmPage
from ui.logs_page import LogsPage
from ui.system_page import SystemPage
from ui.settings_page import SettingsPage

from core.alarm import AlarmEngine


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Yer İstasyonu Yazılımı")
        self.resize(1400, 850)

        self.popup_enabled = True
        self.auto_record_enabled = False
        self.log_file = "data/telemetry_log.csv"

        self.last_telemetry_time = time.monotonic()

        self.alarm_engine = AlarmEngine()

        container = QWidget()
        main_layout = QHBoxLayout()

        self.sidebar = SideBar()
        self.pages = QStackedWidget()

        self.dashboard_page = Dashboard()
        self.telemetry_page = TelemetryPage()
        self.map_page = MapPage()
        self.graphs_page = GraphsPage()
        self.command_page = CommandPage()
        self.alarm_page = AlarmPage()
        self.logs_page = LogsPage()
        self.system_page = SystemPage()
        self.settings_page = SettingsPage()

        self.page_map = {
            "dashboard": 0,
            "telemetry": 1,
            "map": 2,
            "graphs": 3,
            "command": 4,
            "alarm": 5,
            "logs": 6,
            "system": 7,
            "settings": 8
        }

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.telemetry_page)
        self.pages.addWidget(self.map_page)
        self.pages.addWidget(self.graphs_page)
        self.pages.addWidget(self.command_page)
        self.pages.addWidget(self.alarm_page)
        self.pages.addWidget(self.logs_page)
        self.pages.addWidget(self.system_page)
        self.pages.addWidget(self.settings_page)

        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.pages)

        container.setLayout(main_layout)
        self.setCentralWidget(container)

        self.prepare_log_file()

        self.connect_sidebar()
        self.connect_alarm_system()
        self.connect_dashboard_shortcuts()
        self.connect_settings()

        self.start_watchdog()


    def connect_sidebar(self):

        page_names = [
            "dashboard",
            "telemetry",
            "map",
            "graphs",
            "command",
            "alarm",
            "logs",
            "system",
            "settings"
        ]

        for index, page_name in enumerate(page_names):
            self.sidebar.buttons[index].clicked.connect(
                lambda checked, name=page_name: self.show_page(name)
            )


    def connect_dashboard_shortcuts(self):

        self.dashboard_page.page_requested.connect(
            self.show_page
        )


    def connect_alarm_system(self):

        self.dashboard_page.telemetry_updated.connect(
            self.handle_telemetry_update
        )

        self.alarm_page.device_toggle_requested.connect(
            self.handle_device_toggle
        )


    def connect_settings(self):

        self.settings_page.theme_changed.connect(self.apply_theme)
        self.settings_page.popup_changed.connect(self.set_popup_enabled)
        self.settings_page.auto_record_changed.connect(self.set_auto_record_enabled)


    def start_watchdog(self):

        self.watchdog_timer = QTimer()
        self.watchdog_timer.timeout.connect(self.watchdog_loop)
        self.watchdog_timer.start(500)


    def watchdog_loop(self):

        elapsed = time.monotonic() - self.last_telemetry_time

        self.alarm_page.update_watchdog_status(elapsed)

        alarms = self.alarm_engine.check_watchdog(elapsed)

        for alarm in alarms:

            self.alarm_page.add_alarm(
                alarm["message"],
                alarm["level"]
            )

            if self.popup_enabled and alarm["level"] == "critical":
                QApplication.beep()
                self.show_alarm_popup(
                    alarm["message"],
                    alarm["level"]
                )


    def show_page(self, page_name):

        index = self.page_map.get(page_name)

        if index is not None:
            self.pages.setCurrentIndex(index)

            if page_name == "logs":
                self.logs_page.load_logs()


    def handle_telemetry_update(self, data):

        self.last_telemetry_time = time.monotonic()

        self.handle_alarm_check(data)

        if self.auto_record_enabled:
            self.save_telemetry(data)


    def handle_alarm_check(self, data):

        self.alarm_page.update_health_status(data)

        alarms = self.alarm_engine.check(data)

        for alarm in alarms:

            self.alarm_page.add_alarm(
                alarm["message"],
                alarm["level"]
            )

            if self.popup_enabled and alarm["level"] == "critical":
                QApplication.beep()
                self.show_alarm_popup(
                    alarm["message"],
                    alarm["level"]
                )


    def handle_device_toggle(self, device_key, enabled):

        self.dashboard_page.telemetry_source.simulator.set_device_enabled(
            device_key,
            enabled
        )


    def show_alarm_popup(self, message, level):

        popup = QMessageBox(self)

        if level == "critical":
            popup.setIcon(QMessageBox.Critical)
            popup.setWindowTitle("KRİTİK ALARM")
        else:
            popup.setIcon(QMessageBox.Warning)
            popup.setWindowTitle("UYARI")

        popup.setText(message)

        popup.setInformativeText(
            "ARAS sistemi doğrulanmış bir anomali algıladı."
        )

        popup.setStandardButtons(QMessageBox.Ok)

        popup.exec_()


    def set_popup_enabled(self, enabled):

        self.popup_enabled = enabled


    def set_auto_record_enabled(self, enabled):

        self.auto_record_enabled = enabled

        if enabled:
            self.prepare_log_file()


    def prepare_log_file(self):

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(self.log_file):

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
                        "vertical_speed",
                        "altitude",
                        "latitude",
                        "longitude",
                        "roll",
                        "pitch",
                        "yaw",
                        "apam_active"
                    ]
                )


    def save_telemetry(self, data):

        self.prepare_log_file()

        with open(self.log_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    data["battery"],
                    data["temperature"],
                    data["signal"],
                    data["cpu"],
                    data["ram"],
                    data["speed"],
                    data.get("vertical_speed", 0),
                    data["altitude"],
                    data["latitude"],
                    data["longitude"],
                    data.get("roll", 0),
                    data.get("pitch", 0),
                    data.get("yaw", 0),
                    data.get("apam_active", False)
                ]
            )


    def apply_theme(self, dark_mode):

        app = QApplication.instance()

        if dark_mode:
            app.setStyleSheet(
                """
                QWidget {
                    background-color:#020617;
                    color:white;
                    font-family:"Segoe UI";
                }

                QLabel {
                    color:white;
                }

                QPushButton {
                    background:#0f172a;
                    color:white;
                    border:1px solid #1e3a5f;
                    border-radius:8px;
                    padding:8px;
                }

                QPushButton:hover {
                    background:#1e293b;
                    color:#38bdf8;
                }

                QFrame {
                    background:#0f172a;
                    border:1px solid #1e3a5f;
                    border-radius:12px;
                }

                QTableWidget,
                QTextEdit,
                QLineEdit,
                QComboBox,
                QListWidget {
                    background:#020617;
                    color:white;
                    border:1px solid #1e3a5f;
                    border-radius:8px;
                }

                QHeaderView::section {
                    background:#0f172a;
                    color:#38bdf8;
                    padding:8px;
                    border:1px solid #1e3a5f;
                }
                """
            )

        else:
            app.setStyleSheet(
                """
                QWidget {
                    background-color:#f8fafc;
                    color:#0f172a;
                    font-family:"Segoe UI";
                }

                QLabel {
                    color:#0f172a;
                }

                QPushButton {
                    background:white;
                    color:#0f172a;
                    border:1px solid #cbd5e1;
                    border-radius:8px;
                    padding:8px;
                }

                QPushButton:hover {
                    background:#e2e8f0;
                    color:#0369a1;
                }

                QFrame {
                    background:white;
                    border:1px solid #cbd5e1;
                    border-radius:12px;
                }

                QTableWidget,
                QTextEdit,
                QLineEdit,
                QComboBox,
                QListWidget {
                    background:white;
                    color:#0f172a;
                    border:1px solid #cbd5e1;
                    border-radius:8px;
                }

                QHeaderView::section {
                    background:#e2e8f0;
                    color:#0f172a;
                    padding:8px;
                    border:1px solid #cbd5e1;
                }
                """
            )