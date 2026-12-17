import sys
from MainApplication import *

from PyQt6.QtWidgets import QApplication

def main():
    qapp = QApplication(sys.argv)

    app = MainApplication()
    app.show()
    sys.exit(qapp.exec())

if __name__ == "__main__":
    main()
    