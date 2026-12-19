from PyQt6.QtWidgets import QWidget, QGridLayout, QPushButton, QLabel, QLineEdit, QComboBox, QMessageBox
from PyQt6.QtCore import pyqtSignal

# This class object will be where the user can input each shape's parameters for the custom section.
# Only callable through PartInput
# Receives number of shapes (Shapnum) as an input as well

class Parts(QWidget):

    pltsig = pyqtSignal(list) # signal for when plot button is clicked
    errsig = pyqtSignal() # signal if this widget gets an error

    def __init__(self, Shapnum=0, parent=None):
        super().__init__(parent)
        self.Shapnum = Shapnum # number of part input rows
        self.initUI()
        self.createConnections()
        
    def initUI(self):
        self.lyt = QGridLayout(self)
        # set headers
        LB_Shape = QLabel("Shape")
        self.lyt.addWidget(LB_Shape,0,0)
        LB_refPt = QLabel("refPt")
        self.lyt.addWidget(LB_refPt,0,1)
        LB_dims = QLabel("Dims")
        self.lyt.addWidget(LB_dims,0,2)
        LB_param = QLabel("Params")
        self.lyt.addWidget(LB_param,0,3)

        # create list for the shape inputs
        self.CB_Shape = []
        self.LE_refPt = []
        self.LE_dims = []
        self.LE_param = []
        self.clr_btn = []

        for i in range(self.Shapnum): # run a loop for however many shapes there are
            self.CB_Shape.append(QComboBox()) # Use ComboBox for the types of shapes available
            self.CB_Shape[i].addItems(['Rectangle','Circle','1/2 Circle','1/4 Circle','Triangle','Trapezoid']) # options for shapes
            self.lyt.addWidget(self.CB_Shape[i],i+1,0)
            self.LE_refPt.append(QLineEdit())
            self.LE_refPt[i].setPlaceholderText("(x,y)") # include placeholder text to show required input format
            self.lyt.addWidget(self.LE_refPt[i],i+1,1)
            self.LE_dims.append(QLineEdit())
            self.LE_dims[i].setPlaceholderText("(b,h),D,etc.") # include placeholder text to show required input format
            self.lyt.addWidget(self.LE_dims[i],i+1,2)
            self.LE_param.append(QLineEdit())
            self.LE_param[i].setPlaceholderText("E") # include placeholder text to show required input format
            self.lyt.addWidget(self.LE_param[i],i+1,3)
            self.clr_btn.append(QPushButton("clr"))
            self.lyt.addWidget(self.clr_btn[i],i+1,4)

        # create Plot button to generate section and plot in plotter
        self.plot_btn = QPushButton("Plot")
        self.lyt.addWidget(self.plot_btn,self.Shapnum+1,4)
        
    def createConnections(self): # create a clicked connection for each clr button
        for idx, btn in enumerate(self.clr_btn):
            btn.clicked.connect(lambda checked=False, i=idx: self.clr_btn_clicked(i))
        self.plot_btn.clicked.connect(self.plt_btn_clicked)
    
    def clr_btn_clicked(self,idx): # function that clears the respective row's input. Receives the index for that row's QLineEdits
        self.LE_refPt[idx].clear()
        self.LE_dims[idx].clear()
        self.LE_param[idx].clear()

    def plt_btn_clicked(self): # function to emit pltsig when plot button is clicked. Also transmit a dictionary of all the input shapes. Also clears empty rows
        # scan each row to see if any empty rows need to be deleted
        for row in reversed(range(self.lyt.rowCount())):
            if row not in (self.Shapnum+1, 0): # ignore the plot button row & header row
                edit_item1 = self.lyt.itemAtPosition(row,1).widget().text().strip() # check the first QLineEdit
                edit_item2 = self.lyt.itemAtPosition(row, 2).widget().text().strip()  # check the second QLineEdit
                edit_item3 = self.lyt.itemAtPosition(row, 3).widget().text().strip()  # check the third QLineEdit
                if not all([edit_item1, edit_item2, edit_item3]): # check if any QLineEdit is empty
                    self.remove_and_shift(row) # call function that removes the row and shifts remaining rows

        self.shapes = []  # list of shapes
        for i in range(self.Shapnum): # run through all available shape input
            self.shapes.append([self.CB_Shape[i].currentText(), # store input data of each shape
                                  self.LE_refPt[i].text(),
                                  self.LE_dims[i].text(),
                                  self.LE_param[i].text()])

        if not self.shapes: # if self.shapes is empty emit errsig
            self.errsig.emit()
        else: # emit pltsig for everything else
            self.pltsig.emit(self.shapes)


    def remove_and_shift(self,target_row): # removes the input target row and shifts remaining rows
        rows = self.lyt.rowCount()
        cols = self.lyt.columnCount()

        # first remove reference to the widgets from the lists
        del self.CB_Shape[target_row-1]
        del self.LE_refPt[target_row-1]
        del self.LE_dims[target_row-1]
        del self.LE_param[target_row-1]
        del self.clr_btn[target_row-1]

        # Remove and delete widgets in target_row
        for col in range(cols): # go through each widget in the row
            item = self.lyt.itemAtPosition(target_row, col).widget()
            self.lyt.removeWidget(item) # removes the widget
            item.deleteLater() # delete widget from the layout
        self.Shapnum -= 1

        # Shift all widgets below target_row upward by 1
        for r in range(target_row + 1, rows):
            for col in range(cols):
                item = self.lyt.itemAtPosition(r, col)
                if item is not None:
                    widget = item.widget()
                    if widget is not None:
                        self.lyt.removeWidget(widget)
                        self.lyt.addWidget(widget, r - 1, col)
        self.createConnections()

if __name__ == '__main__': # widget test function
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    w = Parts(2)
    w.show()
    sys.exit(app.exec())