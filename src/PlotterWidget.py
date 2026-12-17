from PyQt6.QtWidgets import QFrame, QGridLayout, QPushButton, QLineEdit
from src.Plotter import *
import numpy as np

class PlotterWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
        #self.initSectionPlot()

    def initUI(self):
        lyt = QGridLayout(self)
        self.canvas = Plotter() # figure for the plot
        lyt.addWidget(self.canvas,0,0)
        #lyt.addWidget(QLineEdit())
        # add the export buttons
        self.expPNG = QPushButton("Export to PNG")
        self.expPDF = QPushButton("Export to PDF")
        lyt.addWidget(self.expPNG,1,0)
        lyt.addWidget(self.expPDF,1,1)

    # initialize the section plot
    def initSectionPlot(self):
        t = np.linspace(0, 10, 501)
        y = np.sin(t)

        self.canvas.plot(t,y,'.')


if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PlotterWidget()
    w.show()
    sys.exit(app.exec())
