from PyQt6.QtWidgets import QFrame, QGridLayout, QMessageBox
from PyQt6.QtCore import pyqtSignal
from math import sin, cos, tan

from src.CrossSection import CrossSection
from src.Plotter import *
from Rectangle import *
from Circle import *
from Triangle import *
from Trapezoid import *
from HalfCircle import *
from QuarterCircle import *
import numpy as np
import random

class PlotterWidget(QFrame):
    pngsig = pyqtSignal()
    pdfsig = pyqtSignal()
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
        self.canvas.redraw() # non-blocking canvas redraw

    def png_btn_clicked(self): # generates a png of the plotted figure when Export to PNG button is clicked
        self.canvas.savePNG()
        self.pngsig.emit() # send signal once export to PNG is complete

    def pdf_btn_clicked(self): # generates a pdf of the plotted figure when Export to PDF button is clicked
        self.canvas.savePDF()
        self.pdfsig.emit() # send signal once export to PDF is complete

    def BuildCS(self,shape_data):
        self.section = CrossSection("Section") # reset CrossSection() object
        i = 0
        for values in shape_data: # go through each shape to determine each shape and it's input and addPart to self.section
            s = values[0] # shape type
            # obtain (x,y) for refPt of each shape
            refPt = values[1].strip("()").split(",")
            if not refPt or len(refPt) != 2: # check if input is incorrect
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
                if not dims or len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0, 0)
                else: # only add part if inputs are valid
                    b, h = map(float, dims)
                    dims = (b,h) # convert to a tuple
                    self.section.addPart(Rectangle(refPt,dims,param))

            elif s == "Circle": # add Circle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain D for dims of each shape
                if not dims or len(dims) != 1: # check if input is incorrect
                    # use default value if input is invalid
                    dims = 0
                else: # only add part if inputs are valid
                    dims = float(dims[0]) # convert to a float
                    self.section.addPart(Circle(refPt,dims,param))

            elif s == "Triangle": # add Triangle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain (B,H) for dims of each shape
                if not dims or len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0,0)
                else: # only add part if inputs are valid
                    b, h = map(float, dims)
                    dims = (b, h)  # convert to a tuple
                    self.section.addPart(Triangle(refPt,dims,param))

            elif s == "Trapezoid": # add Trapezoid() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain (A,B,H) for dims of each shape
                if not dims or len(dims) != 3: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0,0,0)
                else: # only add part if inputs are valid
                    a, b, h = map(float, dims)
                    dims = (a, b, h)  # convert to a tuple
                    self.section.addPart(Trapezoid(refPt,dims,param))

            elif s == "1/2 Circle": # add HalfCircle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain (D,direc) for dims of each shape
                if not dims or len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0,0)
                else: # only add part if inputs are valid
                    d, direc = map(float, dims)
                    dims = (d, direc)  # convert to a tuple
                    self.section.addPart(HalfCircle(refPt,dims,param))

            elif s == "1/4 Circle": # add QuarterCircle() to the CrossSection()
                dims = values[2].strip("()").split(",") # obtain (D,quad) for dims of each shape
                if not dims or len(dims) != 2: # check if input is incorrect
                    # use default value if input is invalid
                    dims = (0,0)
                else: # only add part if inputs are valid
                    d, quad = map(float, dims)
                    dims = (d, quad)  # convert to a tuple
                    self.section.addPart(QuarterCircle(refPt,dims,param))

            shapename = f"shape{i}"
            self.canvas.fill(self.section.shapes[i].x, self.section.shapes[i].y,name=shapename) # plot the shape
            #self.canvas.plot(self.section.shapes[i].center()[0],self.section.shapes[i].center()[1],'x',c='red') # plot centroid of the shape
            i += 1
        self.section.section_properties() # calculates section property of final combined section
        # plot centroid of the section
        self.canvas.plot(self.section.prop["Xc"],self.section.prop["Yc"],'o',color='blue')

        # plotting the stiffest axis and the axis orthogonal to it of the cross-section that goes through the centroid
        # find max and min x & y coordinates of the built cross-section
        xmax = 0;
        xmin = 0;
        ymax = 0;
        ymin = 0
        for i in self.section.shapes:
            mm = i.maxmin()  # saves tuple of max & min coordinates (xmax,xmin,ymax,ymin)
            if mm[0] > xmax:  # updates cross-section xmax value if the part's xmax is larger
                xmax = mm[0]
            if mm[1] < xmin:  # updates cross-section xmin value if the part's xmin is smaller
                xmin = mm[1]
            if mm[2] > ymax:  # updates cross-section ymax value if the part's ymax is larger
                ymax = mm[2]
            if mm[3] < ymin:  # updates cross-section ymin value if the part's ymin is smaller
                ymin = mm[3]

        # creating coordinates for the strong axis
        slope = tan(self.section.prop["theta"] * pi / 180)  # slope of axis (convert theta to radians)
        if slope == 0:
            sx = [xmin, xmax]
            sy = [self.section.prop["Yc"], self.section.prop["Yc"]]
            wx = [self.section.prop["Xc"], self.section.prop["Xc"]]
            wy = [ymin, ymax]

        else:
            yint = self.section.prop["Yc"] - slope * self.section.prop["Xc"]  # b = y - m*x
            xtest = (ymax - yint) / slope  # test using ymax
            ytest = slope * xmax + yint  # test using xmax
            if xtest > xmax or xtest < xmin:  # if x-value from ymax exceeds the max/min x-values, xmax & xmin controls
                xtest = (ymin - yint) / slope
                sx = [xmin, xmax]
                sy = [slope * xmin + yint, slope * xmax + yint]
            else:  # ymax & ymin controls
                sx = [(ymin - yint) / slope, (ymax - yint) / slope]
                sy = [ymin, ymax]
            # creating coordinates for the weak axis (rotate 90 degrees)
            slope = tan(self.section.prop["theta"] * pi / 180 + pi / 2)
            yint = self.section.prop["Yc"] - slope * self.section.prop["Xc"]  # b = y - m*x
            xtest = (ymax - yint) / slope  # test using ymax
            if xtest > xmax or xtest < xmin:  # if x-value from ymax exceeds the max/min x-values, xmax & xmin controls
                wx = [xmin, xmax]
                wy = [slope * xmin + yint, slope * xmax + yint]
            else:  # ymax & ymin controls
                wx = [(ymin - yint) / slope, (ymax - yint) / slope]
                wy = [ymin, ymax]
        # plot the strong and orthogonal axis
        self.canvas.plot(sx, sy, 'r-.')
        self.canvas.plot(wx, wy, 'r-.')

    def sectProp(self): # Returns self.section
        return self.section

if __name__ == '__main__':
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PlotterWidget()
    w.show()
    sys.exit(app.exec())
