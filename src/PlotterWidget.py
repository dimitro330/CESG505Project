from PyQt6.QtWidgets import QFrame, QGridLayout, QMessageBox

from src.CrossSection import CrossSection
from src.Plotter import *
from Rectangle import *
from Circle import *
import numpy as np
import random

class PlotterWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.section = CrossSection("Section")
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
    def SectionPlot(self,shape_data):
        self.canvas.clear() # clears the object's axes
        # call BuildCS() to build a CrossSection() object from shape_data
        self.BuildCS(shape_data)
        t = np.linspace(0, 10, 501)
        y = np.sin(random.randint(1,5)*t)
        self.canvas.plot(t,y)
        self.canvas.redraw() # non-blocking canvas redraw

    def png_btn_clicked(self): # generates a png of the plotted figure when Export to PNG button is clicked
        self.canvas.savePNG()

    def pdf_btn_clicked(self): # generates a pdf of the plotted figure when Export to PDF button is clicked
        self.canvas.savePDF()

    def BuildCS(self,shape_data):
        for key in shape_data: # go through each key to determine each shape and it's input and addPart to self.section
            # obtain (x,y) for refPt of each shape
            refPt = shape_data[key][1].strip("()").split(",")
            if len(refPt) != 2: # check if input is incorrect
                # use default value if input is invalid
                refPt = (0, 0)
                param = 0
            else:
                x, y = map(float, refPt)
                refPt = (x,y) # convert to a tuple

            if key == "Rectangle": # add Rectangle() to the CrossSection()
                dims = shape_data[key][2].strip("()").split(",") # obtain (b,h) for dims of each shape
                if len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0, 0)
                else:
                    b, h = map(float, dims)
                    dims = (b,h) # convert to a tuple
                self.section.addPart(Rectangle(refPt,dims,param))
            elif key == "Circle": # add Circle() to the CrossSection()
                dims = shape_data[key][2].strip("()").split(",") # obtain D for dims of each shape
                if len(refPt) != 1: # check if input is incorrect
                    # use default value if input is invalid
                    dims = 0
                else:
                    D = float(dims)
                    dims = D # convert to a tuple
                self.section.addPart(Circle(refPt,dims,param))


if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PlotterWidget()
    w.show()
    sys.exit(app.exec())
