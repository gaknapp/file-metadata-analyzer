import sys

from PyQt6.QtWidgets import QApplication

from logic import Logic

def main() -> None:
    app = QApplication(sys.argv)
    window = Logic()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()