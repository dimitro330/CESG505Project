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

    def initUI(self):
        widget = QWidget()
        self.partinput = PartInput()
        self.plotter = PlotterWidget()
        self.propdisplay = PropDisplay()

        lyt = QHBoxLayout(self) # create horizontal layout to set the three main widgets
        lyt.addWidget(self.partinput)
        lyt.addWidget(self.plotter)
        lyt.addWidget(self.propdisplay)

