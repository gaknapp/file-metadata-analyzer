# AI assisted with GUI integration, application logic, input validation,
# defensive file handling, exception handling, and documentation.

import os

from PyQt6.QtWidgets import QFileDialog, QMainWindow, QTableWidgetItem

from gui import Ui_MainWindow
from metadata import compare_hash, generate_hash, get_metadata
from storage import export_csv

class Logic(QMainWindow, Ui_MainWindow):
    """Connects the graphical interface to file analysis and reporting functions."""
    def __init__(self) -> None:
        """Initializes the graphical interface and connects application controls."""
        super().__init__()
        self.setupUi(self)

        # Store the current analysis results for verification and exporting.
        self.metadata: dict = {}
        self.calculated_hash: str = ""

        # Connect graphical interface controls to their corresponding methods.
        self.button_browse.clicked.connect(self.browse_file)
        self.button_analyze.clicked.connect(self.analyze_file)
        self.button_verify.clicked.connect(self.verify_integrity)
        self.button_export.clicked.connect(self.export_report)
        self.button_clear.clicked.connect(self.clear_results)

        self.input_path.textChanged.connect(self.reset_analysis)
        self.input_hash.textChanged.connect(self.reset_verification)

    def browse_file(self) -> None:
        """Allows the user to select a file through a file selection dialog."""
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
        """Extracts metadata, calculates a SHA-256 hash, and displays the results."""
        self.reset_analysis()

        file_path = self.input_path.text().strip()

        # Support quoted file paths copied from Windows File Explorer.
        if file_path.startswith('"') and file_path.endswith('"'):
            file_path = file_path[1:-1]

        if not file_path:
            self.label_status.setText("Status: Enter or select a file path.")
            return

        try:
            if not os.path.isfile(file_path):
                raise ValueError("Invalid file path.")

            # Record the file's initial state before beginning analysis.
            initial_stats = os.stat(file_path)

            metadata = get_metadata(file_path)
            calculated_hash = generate_hash(file_path)

            # Retrieve the file's state again to detect changes during analysis.
            final_stats = os.stat(file_path)

            # Compare file size, modification time, and filesystem identifiers
            # to detect common forms of file modification or replacement.
            # This is a basic integrity safeguard, not a forensic guarantee.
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
        """Populates the metadata table with the current analysis results."""
        self.table_metadata.setRowCount(0)

        for property_name, value in self.metadata.items():
            # Hashes and verification results are displayed in separate GUI fields.
            if property_name in ("SHA-256 Hash", "Integrity Status"):
                continue

            row = self.table_metadata.rowCount()

            self.table_metadata.insertRow(row)
            self.table_metadata.setItem(row, 0, QTableWidgetItem(property_name))
            self.table_metadata.setItem(row, 1, QTableWidgetItem(str(value)))

    def reset_analysis(self) -> None:
        """Clears previously calculated metadata and integrity results."""
        # Prevent previous analysis results from being associated with another file.
        self.metadata.clear()
        self.calculated_hash = ""

        self.table_metadata.setRowCount(0)
        
        self.output_hash.clear()

        self.label_integrity.setText("Integrity Status: Not Verified")
        self.label_status.setText("Status: No analysis available.")

    def verify_integrity(self) -> None:
        """Compares the calculated hash against a user-provided reference hash."""
        if not self.calculated_hash:
            self.label_status.setText("Status: Analyze a file first.")
            return

        expected_hash = self.input_hash.text().strip().lower()

        try:
            # Compare the previously calculated hash against the reference hash.
            # The reliability of verification depends on the reference being trustworthy.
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
        """Invalidates the previous verification result when the reference hash changes."""
        self.label_integrity.setText("Integrity Status: Not Verified")

        if self.metadata:
            # Remove outdated verification information from future CSV reports.
            self.metadata.pop("Expected SHA-256 Hash", None)
            self.metadata["Integrity Status"] = "Not Verified"

            self.label_status.setText("Status: Expected hash changed. Verify again.")

    def clear_results(self) -> None:
        """Resets application data and graphical interface fields."""
        self.input_path.clear()
        self.input_hash.clear()

        # Reuse the existing reset method to clear stored analysis results.
        self.reset_analysis()

        self.label_status.setText("Status: No file selected.")
        self.input_path.setFocus()

    def export_report(self) -> None:
        """Exports the current analysis results while protecting the analyzed file."""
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
            # Protect the analyzed file from accidental overwriting.
            # Preserving original data is an important principle in digital forensics.
            # Reference: https://csrc.nist.gov/pubs/sp/800/86/final
            source_path = self.metadata["File Location"]

            if os.path.normcase(os.path.realpath(file_path)) == os.path.normcase(os.path.realpath(source_path)):
                self.label_status.setText("Status: Cannot overwrite the analyzed file.")
                return

            if os.path.exists(file_path) and os.path.exists(source_path):
                # Check whether different paths refer to the same underlying file.
                if os.path.samefile(file_path, source_path):
                    self.label_status.setText("Status: Cannot overwrite the analyzed file.")
                    return

            export_csv(self.metadata, file_path)

            self.label_status.setText("Status: CSV report exported successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to export CSV report.")