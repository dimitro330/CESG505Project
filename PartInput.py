from ast import Num
from PyQt6.QtWidgets import QWidget, QGridLayout, QPushButton, QLabel, QLineEdit, QMessageBox
from Parts import *

# This class object will receive user input on how many standard parts are needed to create a custom section
# There will also be a plot button to plot the input parts data once complete

class PartInput(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.Shapnum = 0
        self.initUI()
        self.createConnections()
        
    def initUI(self):
        self.lyt = QGridLayout(self)
        # set input for number of shapes
        LB_ShapNum = QLabel("Number of Shapes:")
        self.lyt.addWidget(LB_ShapNum,0,0,1,2)
        self.LE_ShapNum = QLineEdit()
        self.lyt.addWidget(self.LE_ShapNum,0,2,1,3)
        # create OK button to generate part inputs
        self.ok_btn = QPushButton("OK")
        self.lyt.addWidget(self.ok_btn,1,4)
        # create template widget for inputting parts
        self.Parts = Parts(self.Shapnum)
        self.lyt.addWidget(self.Parts,2,0,1,5)
    
    def createConnections(self): # create any button connections
        self.ok_btn.clicked.connect(self.ok_btn_clicked) # when OK button is clicked
    
    def ok_btn_clicked(self): # check number of shapes input and resets the Parts widget
        try:
            num = int(self.LE_ShapNum.text())
            if num <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter a positive whole number.")
            return

        if num != self.Shapnum: # only perform the reset if the input number is different from previous input
            # Create a new Parts widget
            new_Parts = Parts(num)
            # Replace the previous Parts widget in lyt
            self.lyt.replaceWidget(self.Parts, new_Parts)
            # Delete the previous Parts widget and update the reference
            self.Parts.deleteLater()
            self.Parts = new_Parts
            # Resize the window to fit the new grid
            self.adjustSize()
            # reset the new input value
            self.Shapnum = num
        
    
if __name__ == '__main__': # widget test function
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = PartInput()
    w.show()
    sys.exit(app.exec())