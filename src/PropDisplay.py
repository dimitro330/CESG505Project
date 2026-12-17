from PyQt6.QtWidgets import QFrame, QVBoxLayout, QPushButton, QTextBrowser
from PyQt6.QtCore import pyqtSignal

# This object will have the QTextBrowser that will display the calculated section properties of the created section

class PropDisplay(QFrame): # Will be based on a QFrame

    clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()
        self.setConnections()

    def initUI(self):
        self.propdisplay = QTextBrowser(self) # create the QTextBrowser to display the data
        self.btn = QPushButton("Export to csv") # create a push button to export displayed data to a csv file
        lyt = QVBoxLayout(self)
        lyt.addWidget(self.propdisplay) # QTextBrowser on top
        lyt.addWidget(self.btn) # export to csv button at the bottom

    def setConnections(self):
        self.btn.clicked.connect(self.on_clicked)
    
    def on_clicked(self): # exports the data to csv when button is pressed
        #print("clicked")
        pass


if __name__ == '__main__': # test function
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PropDisplay()
    w.show()
    sys.exit(app.exec())
