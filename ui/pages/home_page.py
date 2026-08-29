from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)

        title = QLabel("مرحبًا بك في FashionStyle 👕")
        title.setObjectName("page_title")

        subtitle = QLabel(
            "نظّم ملابسك وأنشئ إطلالاتك بطريقة بسيطة."
        )

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addStretch()