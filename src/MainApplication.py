from PyQt6.QtWidgets import (
    QMainWindow,
    QFrame,
    QWidget,
    QHBoxLayout
)

from PartInput import *
from PlotterWidget import *
from PropDisplay import *

class MainApplication(QFrame):
    def __init__(self, parent=None):
        super(MainApplication, self).__init__(parent)
        self.initUI()
        self.createConnections()

    def initUI(self):
        widget = QWidget()
        self.partinput = PartInput()
        self.plotter = PlotterWidget()
        self.propdisplay = PropDisplay()
        self.propdisplay.hide() # initially hide the property display

        lyt = QHBoxLayout(self) # create horizontal layout to set the three main widgets
        lyt.addWidget(self.partinput) # left widget for inputting parts
        lyt.addWidget(self.plotter) # center widget to display section plot
        lyt.addWidget(self.propdisplay) # right widget to display section properties

    def createConnections(self):
        self.partinput.pltsig.connect(self.plt_btn_clicked) # when plot button from partinput is clicked

    def plt_btn_clicked(self,shapes): # send signal to plotter to plot section from input parts
        self.plotter.SectionPlot(shapes) # calls SectionPlot to read the shape input data and plot the section
        self.propdisplay.display(self.plotter.sectProp()) # displays the calculated properties in propdisplay

