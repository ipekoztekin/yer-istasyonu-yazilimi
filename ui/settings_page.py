from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame,
    QComboBox,
    QLineEdit,
    QPushButton,
    QCheckBox
)

from PyQt5.QtCore import Qt, pyqtSignal


class SettingsPage(QWidget):

    theme_changed = pyqtSignal(bool)
    popup_changed = pyqtSignal(bool)
    auto_record_changed = pyqtSignal(bool)

    def __init__(self):
        super().__init__()

        self.create_ui()


    def create_ui(self):

        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        title = QLabel("🔧 AYARLAR")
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

        communication_panel = self.create_panel("📡 HABERLEŞME AYARLARI")
        comm_layout = communication_panel.layout()

        self.port_combo = QComboBox()
        self.port_combo.addItems(["COM3", "COM4", "COM5", "USB0", "SIMULATION"])

        self.baud_combo = QComboBox()
        self.baud_combo.addItems(["9600", "19200", "57600", "115200"])

        self.protocol_combo = QComboBox()
        self.protocol_combo.addItems(["Serial", "TCP", "UDP", "MQTT", "RF Modem"])

        comm_layout.addWidget(self.form_label("Port"))
        comm_layout.addWidget(self.port_combo)

        comm_layout.addWidget(self.form_label("Baud Rate"))
        comm_layout.addWidget(self.baud_combo)

        comm_layout.addWidget(self.form_label("Protokol"))
        comm_layout.addWidget(self.protocol_combo)

        save_comm = QPushButton("BAĞLANTI AYARLARINI KAYDET")
        save_comm.setFixedHeight(42)
        comm_layout.addWidget(save_comm)

        system_panel = self.create_panel("⚙ SİSTEM AYARLARI")
        system_layout = system_panel.layout()

        self.operator_input = QLineEdit()
        self.operator_input.setPlaceholderText("Operatör adı")

        self.team_input = QLineEdit()
        self.team_input.setPlaceholderText("Takım adı")

        self.auto_record = QCheckBox("Telemetri kayıtlarını otomatik kaydet")
        self.popup_enabled = QCheckBox("Kritik alarmda popup göster")
        self.popup_enabled.setChecked(True)

        self.dark_theme = QCheckBox("Koyu tema aktif")
        self.dark_theme.setChecked(True)

        self.auto_record.stateChanged.connect(self.emit_auto_record)
        self.popup_enabled.stateChanged.connect(self.emit_popup_setting)
        self.dark_theme.stateChanged.connect(self.emit_theme_setting)

        system_layout.addWidget(self.form_label("Operatör"))
        system_layout.addWidget(self.operator_input)

        system_layout.addWidget(self.form_label("Takım"))
        system_layout.addWidget(self.team_input)

        system_layout.addWidget(self.auto_record)
        system_layout.addWidget(self.popup_enabled)
        system_layout.addWidget(self.dark_theme)

        save_system = QPushButton("SİSTEM AYARLARINI KAYDET")
        save_system.setFixedHeight(42)
        system_layout.addWidget(save_system)

        content_layout.addWidget(communication_panel)
        content_layout.addWidget(system_panel)

        main_layout.addLayout(content_layout)

        self.status_label = QLabel(
            "Ayarlar değiştirildiğinde sistem davranışı anlık olarak güncellenir."
        )
        self.status_label.setStyleSheet(
            """
            background:#0f172a;
            color:#e2e8f0;
            border:1px solid #1e3a5f;
            border-radius:15px;
            padding:15px;
            font-size:15px;
            """
        )

        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)


    def create_panel(self, title_text):

        frame = QFrame()
        frame.setStyleSheet(
            """
            QFrame{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }

            QComboBox, QLineEdit{
                background:#020617;
                color:white;
                border:1px solid #1e3a5f;
                border-radius:8px;
                padding:8px;
                font-size:14px;
            }

            QCheckBox{
                color:#e2e8f0;
                font-size:14px;
                padding:6px;
            }

            QPushButton{
                background:#1e293b;
                color:#e2e8f0;
                border:1px solid #334155;
                border-radius:8px;
                font-size:14px;
                font-weight:bold;
            }

            QPushButton:hover{
                background:#334155;
                color:#38bdf8;
            }
            """
        )

        layout = QVBoxLayout()

        title = QLabel(title_text)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            """
            color:#38bdf8;
            font-size:20px;
            font-weight:bold;
            padding:10px;
            """
        )

        layout.addWidget(title)

        frame.setLayout(layout)

        return frame


    def form_label(self, text):

        label = QLabel(text)
        label.setStyleSheet(
            """
            color:#94a3b8;
            font-size:14px;
            font-weight:bold;
            padding-top:8px;
            """
        )

        return label


    def emit_auto_record(self):

        enabled = self.auto_record.isChecked()
        self.auto_record_changed.emit(enabled)

        if enabled:
            self.status_label.setText("Telemetri kayıtları otomatik olarak data/telemetry_log.csv dosyasına yazılacak.")
        else:
            self.status_label.setText("Otomatik telemetri kaydı kapatıldı.")


    def emit_popup_setting(self):

        enabled = self.popup_enabled.isChecked()
        self.popup_changed.emit(enabled)

        if enabled:
            self.status_label.setText("Kritik alarmlarda popup gösterimi aktif.")
        else:
            self.status_label.setText("Popup gösterimi kapatıldı. Alarmlar sadece ARAS kayıtlarına düşecek.")


    def emit_theme_setting(self):

        dark_mode = self.dark_theme.isChecked()
        self.theme_changed.emit(dark_mode)

        if dark_mode:
            self.status_label.setText("Koyu tema aktif edildi.")
        else:
            self.status_label.setText("Açık tema aktif edildi.")