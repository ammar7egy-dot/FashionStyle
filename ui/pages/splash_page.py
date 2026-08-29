from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class SplashPage(QWidget):
    def __init__(self, on_finished):
        super().__init__()

        self.on_finished = on_finished
        self._build_ui()

        QTimer.singleShot(1800, self._finish)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        logo = QLabel("FashionStyle")
        logo.setObjectName("splash_logo")
        logo.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Your style. Your wardrobe.")
        subtitle.setObjectName("splash_subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        layout.addWidget(logo)
        layout.addWidget(subtitle)

    def _finish(self):
        self.on_finished()