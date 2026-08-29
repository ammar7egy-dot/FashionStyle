import sys

from PySide6.QtWidgets import QApplication

from app.app import FashionStyleApp


def main():
    app = QApplication(sys.argv)

    window = FashionStyleApp(app)
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()