from PyQt6.QtWidgets import QFileDialog, QMainWindow

from gui import Ui_MainWindow

class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.button_browse.clicked.connect(self.browse_file)

    def browse_file(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select File",
            "",
            "All Files (*)"
        )

        if not file_path:
            return

        self.input_path.setText(file_path)

        self.label_status.setText("Status: File selected.")

    def analyze_file(self) -> None:
        pass

    def verify_integrity(self) -> None:
        pass

    def clear_results(self) -> None:
        pass

    def export_report(self) -> None:
        pass