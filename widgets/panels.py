from PyQt5.QtWidgets import QFrame, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt



class InfoPanel(QFrame):

    def __init__(self,title):

        super().__init__()


        self.setStyleSheet(
            """
            QFrame{

                background:#091522;

                border-radius:15px;

                border:1px solid #12345a;

                padding:15px;

            }

            """
        )


        layout = QVBoxLayout()


        self.title = QLabel(title)


        self.title.setStyleSheet(
            """
            color:#00d9ff;

            font-size:20px;

            font-weight:bold;

            """
        )


        self.content = QLabel()


        self.content.setStyleSheet(
            """
            color:white;

            font-size:16px;

            """
        )


        layout.addWidget(
            self.title
        )

        layout.addWidget(
            self.content
        )


        self.setLayout(
            layout
        )



    def set_text(self,text):

        self.content.setText(
            text
        )