from PySide6.QtWidgets import QMainWindow

from ui.main_window import MainWindow
from ui.theme.theme import ThemeManager


class FashionStyleApp(QMainWindow):
    def __init__(self, app):
        super().__init__()

        self.theme_manager = ThemeManager(app)

        self.ui = MainWindow(self.theme_manager)
        self.setCentralWidget(self.ui)

        self.setWindowTitle("FashionStyle")
        self.resize(1200, 750)