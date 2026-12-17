from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton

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

    def plot(self, x, y, style='-', **kwargs):
        return self._ax.plot(x, y, style, **kwargs)

    def clear(self): # clears self._ax
        return self._ax.clear()

    def redraw(self): # redraws the plot
        return self._canvas.draw_idle()

    def savePNG(self): # saves the figure to PNG
        self._canvas.figure.savefig("plot.png", dpi=300, bbox_inches="tight")

    def savePDF(self):  # saves the figure to PDF
        self._canvas.figure.savefig("plot.pdf", dpi=300, bbox_inches="tight")