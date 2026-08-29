from PySide6.QtWidgets import QApplication

from ui.theme.colors import DARK_COLORS, LIGHT_COLORS
from ui.theme.stylesheet import build_stylesheet


class ThemeManager:
    def __init__(self, app: QApplication):
        self.app = app
        self.current_theme = "light"

        self.apply_theme()

    def apply_theme(self):
        colors = (
            LIGHT_COLORS
            if self.current_theme == "light"
            else DARK_COLORS
        )

        self.app.setStyleSheet(build_stylesheet(colors))

    def toggle_theme(self):
        self.current_theme = (
            "dark"
            if self.current_theme == "light"
            else "light"
        )

        self.apply_theme()

    def set_theme(self, theme: str):
        if theme not in ("light", "dark"):
            return

        self.current_theme = theme
        self.apply_theme()