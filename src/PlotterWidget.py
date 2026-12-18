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
        # call BuildCS() to build a CrossSection() object from shape_data and to plot
        self.BuildCS(shape_data)
        #print(shape_data)
        self.canvas.redraw() # non-blocking canvas redraw

    def png_btn_clicked(self): # generates a png of the plotted figure when Export to PNG button is clicked
        self.canvas.savePNG()

    def pdf_btn_clicked(self): # generates a pdf of the plotted figure when Export to PDF button is clicked
        self.canvas.savePDF()

    def BuildCS(self,shape_data):
        self.section = CrossSection("Section") # reset CrossSection() object
        i = 0
        for key, values in shape_data.items(): # go through each key to determine each shape and it's input and addPart to self.section

            s = values[0] # shape type
            # obtain (x,y) for refPt of each shape
            refPt = values[1].strip("()").split(",")
            if len(refPt) != 2: # check if input is incorrect
                # use default value if input is invalid
                refPt = (0, 0)
                param = 0
            else: # extract refPt & param if input is valid
                x, y = map(float, refPt)
                refPt = (x,y) # convert to a tuple
                param = {"E":float(values[3])}
            # check which shape type is each shape input
            if s == "Rectangle": # add Rectangle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain (b,h) for dims of each shape
                if len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0, 0)
                else:
                    b, h = map(float, dims)
                    dims = (b,h) # convert to a tuple
                self.section.addPart(Rectangle(refPt,dims,param))

            elif s == "Circle": # add Circle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain D for dims of each shape
                if len(dims) != 1: # check if input is incorrect
                    # use default value if input is invalid
                    dims = 0
                else:
                    dims = float(dims[0]) # convert to a float
                print(dims)
                self.section.addPart(Circle(refPt,dims,param))
            #self.section.shapes[i].draw() # create x & y-coordinate for each added shape
            self.canvas.fill(self.section.shapes[i].x, self.section.shapes[i].y) # plot the shape
            self.canvas.plot(self.section.shapes[i].center()[0],self.section.shapes[i].center()[1],'x') # plot centroid of the shape
            i += 1

    def sectProp(self): # calculates and returns the section properties from self.section
        return self.section.section_properties()

if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PlotterWidget()
    w.show()
    sys.exit(app.exec())
