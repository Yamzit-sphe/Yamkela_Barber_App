
import flet as ft

from screens.login import show_login_screen
from screens.register import show_register_screen
from screens.booking import show_bookings_screen

from components.theme import BACKGROUND

def main(page: ft.Page):

    # Application settings
    page.title = "Barber Booking System"
    page.bgcolor = BACKGROUND
    page.padding = 20

    # Display Login screen
    def go_login():

        page.clean()

        show_login_screen(
            page,
            on_register=go_register,
            on_login_success=go_booking
        )

    # Display Register screen
    def go_register():

        page.clean()

        show_register_screen(
            page,
            on_login=go_login
        )

    # Display Booking screen
    def go_booking(logged_user):

        page.clean()

        show_bookings_screen(
            page,
            logged_user,
            on_logout=go_login
        )

    # Start the application on Login
    go_login()

# Run the application
ft.run(main)