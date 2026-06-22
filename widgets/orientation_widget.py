from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import (
    QPainter,
    QColor,
    QPen,
    QBrush,
    QFont
)

from PyQt5.QtCore import Qt


class OrientationWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.roll = 0
        self.pitch = 0
        self.yaw = 0

        self.setMinimumHeight(260)

        self.setStyleSheet(
            """
            QWidget{
                background:#0f172a;
                border:1px solid #1e3a5f;
                border-radius:15px;
            }
            """
        )


    def update_orientation(self, roll, pitch, yaw):

        self.roll = roll
        self.pitch = pitch
        self.yaw = yaw

        self.update()


    def paintEvent(self, event):

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        painter.fillRect(
            self.rect(),
            QColor("#0f172a")
        )

        self.draw_title(painter)
        self.draw_horizon(painter)
        self.draw_satellite(painter)
        self.draw_values(painter)


    def draw_title(self, painter):

        painter.setPen(QColor("#38bdf8"))
        painter.setFont(QFont("Segoe UI", 13, QFont.Bold))

        painter.drawText(
            0,
            28,
            self.width(),
            30,
            Qt.AlignCenter,
            "🛰 UYDU YÖNELİMİ / IMU"
        )


    def draw_horizon(self, painter):

        center_x = self.width() / 2
        center_y = self.height() / 2 + 15

        painter.save()

        painter.translate(center_x, center_y)
        painter.rotate(self.roll)

        pitch_offset = self.pitch * 3

        sky_brush = QBrush(QColor("#0ea5e9"))
        ground_brush = QBrush(QColor("#334155"))

        painter.setBrush(sky_brush)
        painter.setPen(Qt.NoPen)

        painter.drawRect(
            -160,
            -120 + int(pitch_offset),
            320,
            120
        )

        painter.setBrush(ground_brush)

        painter.drawRect(
            -160,
            int(pitch_offset),
            320,
            120
        )

        pen = QPen(QColor("#e2e8f0"))
        pen.setWidth(3)
        painter.setPen(pen)

        painter.drawLine(
            -160,
            int(pitch_offset),
            160,
            int(pitch_offset)
        )

        painter.restore()

        frame_pen = QPen(QColor("#1e3a5f"))
        frame_pen.setWidth(2)
        painter.setPen(frame_pen)
        painter.setBrush(Qt.NoBrush)

        painter.drawRoundedRect(
            int(center_x - 165),
            int(center_y - 125),
            330,
            250,
            15,
            15
        )


    def draw_satellite(self, painter):

        center_x = self.width() / 2
        center_y = self.height() / 2 + 15

        painter.save()

        painter.translate(center_x, center_y)
        painter.rotate(self.roll)

        body_pen = QPen(QColor("#38bdf8"))
        body_pen.setWidth(3)

        painter.setPen(body_pen)
        painter.setBrush(QColor("#020617"))

        painter.drawRoundedRect(
            -45,
            -28,
            90,
            56,
            10,
            10
        )

        painter.setBrush(QColor("#0ea5e9"))

        painter.drawRect(-125, -18, 70, 36)
        painter.drawRect(55, -18, 70, 36)

        painter.drawLine(-55, 0, -45, 0)
        painter.drawLine(45, 0, 55, 0)

        axis_pen = QPen(QColor("#f97316"))
        axis_pen.setWidth(2)
        painter.setPen(axis_pen)

        painter.drawLine(0, 0, 0, -70)

        painter.setPen(QColor("#f97316"))
        painter.setFont(QFont("Segoe UI", 9, QFont.Bold))
        painter.drawText(6, -72, "Z")

        painter.restore()


    def draw_values(self, painter):

        if abs(self.roll) < 8 and abs(self.pitch) < 8:
            status = "STABLE"
            status_color = "#22c55e"

        elif abs(self.roll) < 18 and abs(self.pitch) < 15:
            status = "CORRECTION"
            status_color = "#f97316"

        else:
            status = "CRITICAL"
            status_color = "#ef4444"

        painter.setFont(QFont("Segoe UI", 10, QFont.Bold))

        painter.setPen(QColor("#e2e8f0"))
        painter.drawText(15, self.height() - 90, f"ROLL  : {self.roll:.1f}°")
        painter.drawText(15, self.height() - 68, f"PITCH : {self.pitch:.1f}°")
        painter.drawText(15, self.height() - 46, f"YAW   : {self.yaw:.1f}°")

        painter.setPen(QColor(status_color))
        painter.drawText(15, self.height() - 20, f"ADCS  : {status}")

        painter.setPen(QColor("#94a3b8"))
        painter.setFont(QFont("Segoe UI", 9))
        painter.drawText(
            self.width() - 150,
            self.height() - 20,
            "Roll / Pitch / Yaw"
        )