from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.pages.home_page import HomePage
from ui.pages.splash_page import SplashPage
from ui.widgets.base_button import BaseButton


class MainWindow(QWidget):
    def __init__(self, theme_manager):
        super().__init__()

        self.theme_manager = theme_manager
        self.active_button = None

        self.setObjectName("main_window")
        self._build_ui()

    def _build_ui(self):
        self.pages = QStackedWidget()

        self.splash_page = SplashPage(self.show_main)
        self.main_page = self._create_main_page()

        self.pages.addWidget(self.splash_page)
        self.pages.addWidget(self.main_page)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.pages)

    def _create_main_page(self):
        page = QWidget()

        layout = QHBoxLayout(page)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(24)

        sidebar = self._create_sidebar()

        content = QFrame()
        content.setObjectName("content")

        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)

        self.content_pages = QStackedWidget()

        self.home_page = HomePage()
        self.content_pages.addWidget(self.home_page)

        content_layout.addWidget(self.content_pages)

        layout.addWidget(sidebar)
        layout.addWidget(content, 1)

        return page

    def _create_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 24, 20, 24)
        layout.setSpacing(8)

        logo = QLabel("FashionStyle")
        logo.setObjectName("logo")

        self.home_button = BaseButton("🏠  الرئيسية")
        self.closet_button = BaseButton("👕  خزانتي")
        self.outfits_button = BaseButton("👗  إطلالاتي")
        self.theme_button = BaseButton("🌙  الوضع الداكن")

        self.home_button.clicked.connect(
            lambda: self.show_page(
                self.home_page,
                self.home_button
            )
        )

        self.theme_button.clicked.connect(self.toggle_theme)

        layout.addWidget(logo)
        layout.addSpacing(30)
        layout.addWidget(self.home_button)
        layout.addWidget(self.closet_button)
        layout.addWidget(self.outfits_button)
        layout.addStretch()
        layout.addWidget(self.theme_button)

        self.home_button.set_active(True)
        self.active_button = self.home_button

        return sidebar

    def show_page(self, page, button=None):
        self.content_pages.setCurrentWidget(page)

        if self.active_button:
            self.active_button.set_active(False)

        if button:
            button.set_active(True)
            self.active_button = button

    def toggle_theme(self):
        self.theme_manager.toggle_theme()

        if self.theme_manager.current_theme == "dark":
            self.theme_button.setText("☀️  الوضع الفاتح")
        else:
            self.theme_button.setText("🌙  الوضع الداكن")

    def show_main(self):
        self.pages.setCurrentWidget(self.main_page)