from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton


class BaseButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)

        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(44)
        self.setObjectName("sidebar_button")

    def set_active(self, active):
        self.setProperty("active", active)
        self.style().unpolish(self)
        self.style().polish(self)