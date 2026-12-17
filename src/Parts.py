from PyQt6.QtWidgets import QWidget, QGridLayout, QPushButton, QLabel, QLineEdit, QComboBox
from PyQt6.QtCore import pyqtSignal

# This class object will be where the user can input each shape's parameters for the custom section.
# Only callable through PartInput
# Receives number of shapes (Shapnum) as an input as well

class Parts(QWidget):

    pltsig = pyqtSignal(dict) # signal for when plot button is clicked

    def __init__(self, Shapnum=0, parent=None):
        super().__init__(parent)
        self.Shapnum = Shapnum # int
        self.initUI()
        self.createConnections()
        
    def initUI(self):
        lyt = QGridLayout(self)
        # set headers
        LB_Shape = QLabel("Shape")
        lyt.addWidget(LB_Shape,0,0)
        LB_refPt = QLabel("refPt")
        lyt.addWidget(LB_refPt,0,1)
        LB_dims = QLabel("Dims")
        lyt.addWidget(LB_dims,0,2)
        LB_param = QLabel("Params")
        lyt.addWidget(LB_param,0,3)

        # create list for the shape inputs
        self.CB_Shape = []
        self.LE_refPt = []
        self.LE_dims = []
        self.LE_param = []
        self.clr_btn = []

        for i in range(self.Shapnum): # run a loop for however many shapes there are
            self.CB_Shape.append(QComboBox()) # Use ComboBox for the types of shapes available
            self.CB_Shape[i].addItems(['Rectangle','Circle','1/2 Circle','1/4 Circle','Triangle','Trapezoid']) # options for shapes
            lyt.addWidget(self.CB_Shape[i],i+1,0)
            self.LE_refPt.append(QLineEdit())
            self.LE_refPt[i].setPlaceholderText("(x,y)") # include placeholder text to show required input format
            lyt.addWidget(self.LE_refPt[i],i+1,1)
            self.LE_dims.append(QLineEdit())
            self.LE_dims[i].setPlaceholderText("(b,h),D,etc.") # include placeholder text to show required input format
            lyt.addWidget(self.LE_dims[i],i+1,2)
            self.LE_param.append(QLineEdit())
            self.LE_param[i].setPlaceholderText("E") # include placeholder text to show required input format
            lyt.addWidget(self.LE_param[i],i+1,3)
            self.clr_btn.append(QPushButton("clr"))
            lyt.addWidget(self.clr_btn[i],i+1,4)

        # create Plot button to generate section and plot in plotter
        self.plot_btn = QPushButton("Plot")
        lyt.addWidget(self.plot_btn,self.Shapnum+1,4)
        
    def createConnections(self): # create a clicked connection for each clr button
        for idx, btn in enumerate(self.clr_btn):
            btn.clicked.connect(lambda checked=False, i=idx: self.clr_btn_clicked(i))
        self.plot_btn.clicked.connect(self.plt_btn_clicked)
    
    def clr_btn_clicked(self,idx): # function that clears the respective row's input. Receives the index for that row's QLineEdits
        self.LE_refPt[idx].clear()
        self.LE_dims[idx].clear()
        self.LE_param[idx].clear()

    def plt_btn_clicked(self): # function to emit pltsig when plot button is clicked. Also transmit a dictionary of all the input shapes
        shapes = {} # dictionary of shapes
        for i in range(self.Shapnum): # run through all available shape inputs
            shape_name = "shape"+str(i)
            shapes[shape_name] = [self.CB_Shape[i].currentText(), # store input data of each shape
                                  self.LE_refPt[i].text(),
                                  self.LE_dims[i].text(),
                                  self.LE_param[i].text()]

        self.pltsig.emit(shapes) # emit pltsig with dictionary of shapes

    
if __name__ == '__main__': # widget test function
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = Parts(2)
    w.show()
    sys.exit(app.exec())