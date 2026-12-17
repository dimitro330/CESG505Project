from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from matplotlib.figure import Figure

from matplotlib.backends.backend_qtagg import FigureCanvas
from matplotlib.figure import Figure

import numpy as np

class Plotter(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout()
        self._canvas = FigureCanvas(Figure(figsize=(5,3)))
        self._ax = self._canvas.figure.subplots()
        t = np.linspace(0, 10, 501)
        y = np.sin(t)
        self._ax.plot(t,y)
        layout.addWidget(QPushButton("OK"))
        layout.addWidget(self._canvas)

        #layout.addWidget(QPushButton("Export to PNG"))
    def plot(self, x, y, style='-', **kwargs):
        self._ax.plot(x, y, style, **kwargs)
