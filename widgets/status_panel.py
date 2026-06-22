from PyQt5.QtWidgets import QFrame, QVBoxLayout

from widgets.indicators import StatusIndicator



class SystemStatusPanel(QFrame):

    def __init__(self):

        super().__init__()


        self.setStyleSheet(
            """
            QFrame{

            background:#0f172a;

            border-radius:15px;

            border:1px solid #1e3a5f;

            }

            """
        )


        layout = QVBoxLayout()


        layout.addWidget(
            StatusIndicator(
                "Haberleşme",
                True
            )
        )


        layout.addWidget(
            StatusIndicator(
                "GPS",
                True
            )
        )


        layout.addWidget(
            StatusIndicator(
                "Telemetri",
                True
            )
        )


        self.setLayout(layout)