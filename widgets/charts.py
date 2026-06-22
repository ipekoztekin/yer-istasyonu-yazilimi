import pyqtgraph as pg

from PyQt5.QtWidgets import QWidget, QVBoxLayout



class LineChart(QWidget):

    def __init__(self,title):

        super().__init__()


        layout = QVBoxLayout()


        self.graph = pg.PlotWidget()


        self.graph.setBackground(
            "#050b14"
        )


        self.graph.setTitle(
            title
        )


        self.graph.showGrid(
            x=True,
            y=True
        )


        layout.addWidget(
            self.graph
        )


        self.setLayout(
            layout
        )



    def update_data(self,data):

        self.graph.clear()

        self.graph.plot(
            data
        )