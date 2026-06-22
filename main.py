import sys

from PyQt5.QtWidgets import QApplication

from ui.main_window import MainWindow



app = QApplication(sys.argv)



# Tema yükleme

with open(
    "resources/style.css",
    "r"
) as file:

    app.setStyleSheet(
        file.read()
    )



window = MainWindow()

window.show()



sys.exit(app.exec_())