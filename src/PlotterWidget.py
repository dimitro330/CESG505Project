from PyQt6.QtWidgets import QFrame, QGridLayout, QPushButton, QLineEdit
from src.Plotter import *
import numpy as np
import random

class PlotterWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
        self.createConnections()

    def initUI(self):
        lyt = QGridLayout(self)
        self.canvas = Plotter() # figure for the plot
        lyt.addWidget(self.canvas,0,0,1,2)

        # add the export buttons
        self.expPNG = QPushButton("Export to PNG")
        self.expPDF = QPushButton("Export to PDF")
        lyt.addWidget(self.expPNG,1,0)
        lyt.addWidget(self.expPDF,1,1)

    def createConnections(self):
        self.expPNG.clicked.connect(self.png_btn_clicked)
        self.expPDF.clicked.connect(self.pdf_btn_clicked)

    # Produce the section plot
    def SectionPlot(self):
        self.canvas.clear() # clears the object's axes
        # call XX to build a CrossSection() object
        self.BuildCS()
        t = np.linspace(0, 10, 501)
        y = np.sin(random.randint(1,5)*t)
        self.canvas.plot(t,y,'.')
        self.canvas.redraw() # non-blocking canvas redraw

    def png_btn_clicked(self): # generates a png of the plotted figure when Export to PNG button is clicked
        self.canvas.savePNG()

    def pdf_btn_clicked(self): # generates a pdf of the plotted figure when Export to PDF button is clicked
        self.canvas.savePDF()

    def BuildCS(self):
        pass

if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PlotterWidget()
    w.show()
    sys.exit(app.exec())
