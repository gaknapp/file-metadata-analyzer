from PyQt6.QtWidgets import QMainWindow

from gui import Ui_MainWindow

class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

    def browse_file(self) -> None:
        pass

    def analyze_file(self) -> None:
        pass

    def verify_integrity(self) -> None:
        pass

    def clear_results(self) -> None:
        pass

    def export_report(self) -> None:
        pass