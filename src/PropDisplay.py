from PyQt6.QtWidgets import QFrame, QVBoxLayout, QPushButton, QTextBrowser
from PyQt6.QtCore import pyqtSignal

# This object will have the QTextBrowser that will display the calculated section properties of the created section

class PropDisplay(QFrame): # Will be based on a QFrame

    def __init__(self, parent=None):
        super().__init__(parent)
        self.initUI()

    def initUI(self):
        self.propdisplay = QTextBrowser(self) # create the QTextBrowser to display the datae
        lyt = QVBoxLayout(self)
        lyt.addWidget(self.propdisplay) # QTextBrowser on top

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
