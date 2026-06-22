from PyQt5.QtWidgets import QFrame, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt


class StatusCard(QFrame):

    def __init__(self, title, value):

        super().__init__()


        self.setFixedSize(
            220,
            130
        )


        self.setStyleSheet(
            """
            QFrame{

                background-color:#091522;

                border-radius:15px;

                border:1px solid #12345a;

            }
            """
        )


        layout = QVBoxLayout()


        self.title = QLabel(title)

        self.title.setAlignment(
            Qt.AlignCenter
        )


        self.title.setStyleSheet(
            """
            color:#8ab4d9;
            font-size:15px;
            """
        )



        self.value = QLabel(value)

        self.value.setAlignment(
            Qt.AlignCenter
        )


        self.value.setStyleSheet(
            """
            color:#00d9ff;
            font-size:28px;
            font-weight:bold;
            """
        )


        layout.addWidget(
            self.title
        )

        layout.addWidget(
            self.value
        )


        self.setLayout(
            layout
        )


    def update_value(self,value):

        self.value.setText(
            value
        )