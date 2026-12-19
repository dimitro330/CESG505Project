from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from matplotlib.backends.backend_qtagg import NavigationToolbar2QT as NavigationToolbar

from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure

import numpy as np

class Plotter(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        self._canvas = FigureCanvas(Figure(figsize=(5,5)))
        self._ax = self._canvas.figure.subplots()
        layout.addWidget(self._canvas)
        layout.addWidget(NavigationToolbar(self._canvas,self))

    def plot(self, x, y, style='-', **kwargs):
        self._ax.plot(x, y, style,**kwargs)
        self._ax.set_aspect('equal')

    def fill(self, x, y, style='-', name=None, **kwargs): # plot with a fill and border
        self._ax.fill(x, y, style, label=name,**kwargs)
        self._ax.plot(x, y, style,lw=1,**kwargs)
        self._ax.set_aspect('equal')

    def clear(self): # clears self._ax
        self._ax.clear()

    def redraw(self): # redraws the plot
        self._ax.legend(loc="best")
        self._canvas.draw_idle()

    def savePNG(self): # saves the figure to PNG
        self._canvas.figure.savefig("plot.png", dpi=300, bbox_inches="tight")

    def savePDF(self):  # saves the figure to PDF
        self._canvas.figure.savefig("plot.pdf", dpi=300, bbox_inches="tight")