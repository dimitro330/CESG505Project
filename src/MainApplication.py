from PyQt6.QtWidgets import (
    QMainWindow,
    QFrame,
    QWidget,
    QHBoxLayout
)
from PyQt6.QtGui import QAction

from PartInput import *
from PlotterWidget import *
from PropDisplay import *

class MainApplication(QMainWindow):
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

        lyt = QHBoxLayout(widget) # create horizontal layout to set the three main widgets
        lyt.setContentsMargins(0, 0, 0, 0)
        lyt.setSpacing(0)
        lyt.addWidget(self.partinput) # left widget for inputting parts
        lyt.addWidget(self.plotter) # center widget to display section plot
        lyt.addWidget(self.propdisplay) # right widget to display section properties

        self.setCentralWidget(widget) # put into the central widget

        self.statusBar().showMessage("Ready") # set an initial message in the status bar

        # add a menu bar
        tools = self.menuBar().addMenu("Views")
        self.dispProp = QAction("Display Section Properties",self)
        self.dispProp.triggered.connect(self.toggle_prop)
        tools.addAction(self.dispProp)

    def createConnections(self):
        self.partinput.pltsig.connect(self.plt_btn_clicked) # when plot button from partinput is clicked

    def plt_btn_clicked(self,shapes): # send signal to plotter to plot section from input parts
        self.plotter.SectionPlot(shapes) # calls SectionPlot to read the shape input data and plot the section
        self.propdisplay.display(self.plotter.sectProp()) # displays the calculated properties in propdisplay

    def toggle_prop(self): # show propdisplay
        if self.propdisplay.isVisible(): # if visible hide the widget and change name of the action
            self.propdisplay.hide()
            self.dispProp.setText("Display Section Properties")
        else: # if not visible, show the widget and change the name of the widget
            self.propdisplay.show()
            self.dispProp.setText("Hide Section Properties")

