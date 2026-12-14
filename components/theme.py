
import flet as ft

# Shared application colours
BACKGROUND = "#171A1D"
CARD_BACKGROUND = "#202428"
SECTION_BACKGROUND = "#292E33"

ACCENT = "#E8B65A"
TEXT_COLOR = "#FFFFFF"
MUTED_TEXT = "#C5C5C5"

SUCCESS = "#69D391"
ERROR = "#FF6B6B"

# Reusable container for application screens
def create_screen_card(content, width=540):

    return ft.Container(
        content=content,
        width=width,
        bgcolor=CARD_BACKGROUND,
        padding=28,
        border_radius=22
    )