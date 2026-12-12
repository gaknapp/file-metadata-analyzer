import os

from PyQt6.QtWidgets import QFileDialog, QMainWindow, QTableWidgetItem

from gui import Ui_MainWindow
from metadata import compare_hash, generate_hash, get_metadata
from storage import export_csv

class Logic(QMainWindow, Ui_MainWindow):

    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.metadata: dict = {}
        self.calculated_hash: str = ""

        self.button_browse.clicked.connect(self.browse_file)
        self.button_analyze.clicked.connect(self.analyze_file)
        self.button_verify.clicked.connect(self.verify_integrity)
        self.button_export.clicked.connect(self.export_report)
        self.button_clear.clicked.connect(self.clear_results)

        self.input_path.textChanged.connect(self.reset_analysis)
        self.input_hash.textChanged.connect(self.reset_verification)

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
        self.reset_analysis()

        file_path = self.input_path.text().strip()

        if file_path.startswith('"') and file_path.endswith('"'):
            file_path = file_path[1:-1]

        if not file_path:
            self.label_status.setText("Status: Enter or select a file path.")
            return

        try:
            if not os.path.isfile(file_path):
                raise ValueError("Invalid file path.")

            initial_stats = os.stat(file_path)

            metadata = get_metadata(file_path)
            calculated_hash = generate_hash(file_path)

            final_stats = os.stat(file_path)

            if (
                initial_stats.st_size != final_stats.st_size
                or initial_stats.st_mtime_ns != final_stats.st_mtime_ns
                or initial_stats.st_ino != final_stats.st_ino
                or initial_stats.st_dev != final_stats.st_dev
            ):
                self.label_status.setText("Status: File changed during analysis. Please try again.")
                return

            self.metadata = metadata
            self.calculated_hash = calculated_hash

            self.metadata["SHA-256 Hash"] = self.calculated_hash
            self.metadata["Integrity Status"] = "Not Verified"

            self.update_metadata_table()
            self.output_hash.setText(self.calculated_hash)

            self.label_status.setText("Status: File analyzed successfully.")

        except ValueError:
            self.label_status.setText("Status: Invalid file path.")

        except PermissionError:
            self.label_status.setText("Status: Permission denied.")

        except OSError:
            self.label_status.setText("Status: Unable to access file.")

        except OverflowError:
            self.label_status.setText("Status: Unable to process file timestamp.")

    def update_metadata_table(self) -> None:
        self.table_metadata.setRowCount(0)

        for property_name, value in self.metadata.items():
            if property_name in ("SHA-256 Hash", "Integrity Status"):
                continue

            row = self.table_metadata.rowCount()

            self.table_metadata.insertRow(row)
            self.table_metadata.setItem(row, 0, QTableWidgetItem(property_name))
            self.table_metadata.setItem(row, 1, QTableWidgetItem(str(value)))

    def reset_analysis(self) -> None:
        self.metadata.clear()
        self.calculated_hash = ""

        self.table_metadata.setRowCount(0)
        self.output_hash.clear()

        self.label_integrity.setText("Integrity Status: Not Verified")
        self.label_status.setText("Status: No analysis available.")

    def verify_integrity(self) -> None:
        if not self.calculated_hash:
            self.label_status.setText("Status: Analyze a file first.")
            return

        expected_hash = self.input_hash.text().strip().lower()

        try:
            hashes_match = compare_hash(self.calculated_hash, expected_hash)

        except ValueError:
            self.label_status.setText("Status: Enter a valid 64-character SHA-256 hash.")
            return

        if hashes_match:
            result = "Match"
        else:
            result = "Mismatch"

        self.metadata["Expected SHA-256 Hash"] = expected_hash
        self.metadata["Integrity Status"] = result

        self.label_integrity.setText(f"Integrity Status: {result}")
        self.label_status.setText("Status: Integrity comparison completed.")

    def reset_verification(self) -> None:
        self.label_integrity.setText("Integrity Status: Not Verified")

        if self.metadata:
            self.metadata.pop("Expected SHA-256 Hash", None)
            self.metadata["Integrity Status"] = "Not Verified"

            self.label_status.setText("Status: Expected hash changed. Verify again.")

    def clear_results(self) -> None:
        self.input_path.clear()
        self.input_hash.clear()

        self.reset_analysis()

        self.label_status.setText("Status: No file selected.")
        self.input_path.setFocus()

    def export_report(self) -> None:
        if not self.metadata:
            self.label_status.setText("Status: Analyze a file first.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export CSV Report",
            "metadata_report.csv",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".csv"):
            file_path += ".csv"

        try:
            source_path = self.metadata["File Location"]

            if os.path.normcase(os.path.realpath(file_path)) == os.path.normcase(os.path.realpath(source_path)):
                self.label_status.setText("Status: Cannot overwrite the analyzed file.")
                return

            if os.path.exists(file_path) and os.path.exists(source_path):
                if os.path.samefile(file_path, source_path):
                    self.label_status.setText("Status: Cannot overwrite the analyzed file.")
                    return

            export_csv(self.metadata, file_path)

            self.label_status.setText("Status: CSV report exported successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to export CSV report.")