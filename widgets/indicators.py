from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt



class StatusIndicator(QLabel):


    def __init__(self,text,status=True):

        super().__init__()


        self.setAlignment(
            Qt.AlignCenter
        )


        self.setFixedHeight(
            35
        )


        self.set_status(
            text,
            status
        )



    def set_status(self,text,status):

        if status:

            self.setText(
                "● " + text
            )

            self.setStyleSheet(
                """
                color:#00ff88;
                font-size:16px;
                """
            )

        else:

            self.setText(
                "● " + text
            )


            self.setStyleSheet(
                """
                color:#ff4444;
                font-size:16px;
                """
            )