def build_stylesheet(colors):
    return f"""
    QWidget {{
        background-color: {colors["background"]};
        color: {colors["primary"]};
        font-family: "Segoe UI";
    }}

    QFrame#sidebar {{
        background-color: {colors["surface"]};
        border: 1px solid {colors["border"]};
        border-radius: 18px;
    }}

    QFrame#content {{
        background-color: {colors["surface"]};
        border-radius: 18px;
    }}

    QLabel#logo {{
        font-size: 22px;
        font-weight: 700;
    }}

    QLabel#page_title {{
        font-size: 30px;
        font-weight: 700;
    }}

    QLabel#splash_logo {{
        font-size: 42px;
        font-weight: 800;
    }}

    QLabel#splash_subtitle {{
        font-size: 16px;
        color: {colors["secondary"]};
    }}

    QPushButton#sidebar_button {{
        background-color: transparent;
        border: none;
        border-radius: 12px;
        padding: 10px 14px;
        text-align: left;
        font-size: 14px;
        color: {colors["primary"]};
    }}

    QPushButton#sidebar_button:hover {{
        background-color: {colors["border"]};
    }}

    QPushButton#sidebar_button[active="true"] {{
        background-color: {colors["primary"]};
        color: {colors["surface"]};
        font-weight: 600;
    }}

    QPushButton#sidebar_button:pressed {{
        background-color: {colors["primary"]};
        color: {colors["surface"]};
    }}
    """