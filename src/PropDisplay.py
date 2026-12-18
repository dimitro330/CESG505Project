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
        self.btn = QPushButton("Export to Excel") # create a push button to export displayed data to a csv file
        lyt = QVBoxLayout(self)
        lyt.addWidget(self.propdisplay) # QTextBrowser on top
        lyt.addWidget(self.btn) # export to csv button at the bottom

    def setConnections(self):
        self.btn.clicked.connect(self.on_clicked)
    
    def on_clicked(self): # exports the data to csv when button is pressed
        pass

    def display(self, section): # displays the section properties in the TextBrowser
        prop = f"""
Section Properties:
Xc     = {section.prop["Xc"]:.3f}
Yc     = {section.prop["Yc"]:.3f}
EA     = {section.prop["EA"]:.3f}
EIxx   = {section.prop["EIxx"]:.3f}
EIyy   = {section.prop["EIyy"]:.3f}
EIxy   = {section.prop["EIxy"]:.3f}
EI1    = {section.prop["EI1"]:.3f}
EI2    = {section.prop["EI2"]:.3f}
theta  = {section.prop["theta"]:.3f}
Part Properties:\n
"""
        # go through each part in the section to print individual part properties
        i = 0
        for s in section.shapes:
            prop = f"{prop}shape{i}"
            prop = f"""{prop}
Shape  = {s.ID}
refPt  = {s.refPt}
dims   = {s.dims}
params = {s.params}
Center = {s.props["center"]}
EA     = {s.props["EA"]:.3f}
EIxx   = {s.props["EIxx"]:.3f}
EIyy   = {s.props["EIyy"]:.3f}
EIxy   = {s.props["EIxy"]:.3f}

"""
            i += 1

        self.propdisplay.setText(prop)

if __name__ == '__main__': # test function
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PropDisplay()
    w.show()
    sys.exit(app.exec())
