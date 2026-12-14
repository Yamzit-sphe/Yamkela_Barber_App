
import flet as ft

from services.user_service import UserService

from components.theme import (
    BACKGROUND,
    ACCENT,
    TEXT_COLOR,
    MUTED_TEXT,
    SUCCESS,
    ERROR,
    create_screen_card
)

def show_register_screen(page, on_login=None):

    user_service = UserService()

    # Apply shared page background
    page.bgcolor = BACKGROUND
    page.padding = 20

    # First name
    name_field = ft.TextField(
        label="First Name",
        hint_text="Enter your first name",
        prefix_icon=ft.Icons.PERSON,
        width=450
    )

    # Last name
    last_name_field = ft.TextField(
        label="Last Name",
        hint_text="Enter your last name",
        prefix_icon=ft.Icons.PERSON_OUTLINE,
        width=450
    )

    # Email
    email_field = ft.TextField(
        label="Email",
        hint_text="Enter your email",
        prefix_icon=ft.Icons.EMAIL,
        width=450
    )

    # Phone number
    phone_field = ft.TextField(
        label="Phone Number",
        hint_text="Enter your phone number",
        prefix_icon=ft.Icons.PHONE,
        width=450
    )

    # Username
    username_field = ft.TextField(
        label="Username",
        hint_text="Choose your username",
        prefix_icon=ft.Icons.ACCOUNT_CIRCLE,
        width=450
    )

    # Password
    password_field = ft.TextField(
        label="Password",
        hint_text="Create your password",
        password=True,
        can_reveal_password=True,
        prefix_icon=ft.Icons.LOCK,
        width=450
    )

    # Terms and conditions checkbox
    terms_checkbox = ft.Checkbox(
        label="I agree to the terms and conditions",
        value=False
    )

    # Feedback message
    message = ft.Text(
        size=14,
        weight=ft.FontWeight.BOLD
    )

    # Accept terms
    def accept_terms(e):

        terms_checkbox.value = True

        page.pop_dialog()
        page.update()

    # Decline terms
    def decline_terms(e):

        terms_checkbox.value = False

        page.pop_dialog()
        page.update()

    # Open terms dialog
    def open_terms_dialog(e):

        terms_dialog = ft.AlertDialog(
            modal=True,

            title=ft.Text(
                "Terms and Conditions",
                weight=ft.FontWeight.BOLD
            ),

            content=ft.Column(
                controls=[
                    ft.Text("1. You must provide accurate registration details."),
                    ft.Text("2. Keep your account password confidential."),
                    ft.Text("3. You are responsible for your bookings."),
                    ft.Text("4. Cancel appointments if you cannot attend."),
                    ft.Text("5. By accepting, you agree to these conditions.")
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO
            ),

            actions=[
                ft.TextButton(
                    content="Decline",
                    on_click=decline_terms
                ),

                ft.TextButton(
                    content="Accept",
                    on_click=accept_terms
                )
            ]
        )

        page.show_dialog(terms_dialog)

    # Handle checkbox changes
    def terms_changed(e):

        if terms_checkbox.value:

            terms_checkbox.value = False

            page.update()

            open_terms_dialog(e)

    terms_checkbox.on_change = terms_changed

    # Register button functionality
    def register_click(e):

        name = (name_field.value or "").strip()
        last_name = (last_name_field.value or "").strip()
        email = (email_field.value or "").strip()
        phone_number = (phone_field.value or "").strip()
        username = (username_field.value or "").strip()

        # Do not strip the password
        password = password_field.value or ""

        # Validate empty fields
        if not all([
            name,
            last_name,
            email,
            phone_number,
            username,
            password
        ]):

            message.value = "Please complete all fields."
            message.color = ERROR

            page.update()
            return

        # Check terms acceptance
        if not terms_checkbox.value:

            message.value = "Please accept the terms and conditions."
            message.color = ERROR

            page.update()
            return

        # Register the user
        try:

            user_service.register_user(
                name=name,
                last_name=last_name,
                email=email,
                phone_number=phone_number,
                username=username,
                password=password,
                terms_accepted=terms_checkbox.value
            )

            message.value = "Registration successful! You can now log in."
            message.color = SUCCESS

        except ValueError as error:

            message.value = str(error)
            message.color = ERROR

        page.update()

    # Navigate to Login
    def login_click(e):

        if on_login:

            page.clean()
            on_login()

        else:

            message.value = "Login navigation is not connected yet."
            message.color = ERROR

            page.update()

    # Register screen content
    register_content = ft.Column(
        controls=[

          

            ft.Text(
                "Create Your Account",
                size=28,
                weight=ft.FontWeight.BOLD,
                color=TEXT_COLOR
            ),

            ft.Text(
                "Join us and book your next appointment.",
                size=14,
                color=MUTED_TEXT
            ),

            ft.Divider(color=BACKGROUND),

            name_field,
            last_name_field,
            email_field,
            phone_field,
            username_field,
            password_field,

            terms_checkbox,

            message,

            ft.Button(
                content="Create Account",
                #icon=ft.Icons.PERSON_ADD,
                bgcolor=ACCENT,
                color=BACKGROUND,
                width=450,
                on_click=register_click
            ),

            ft.Row(
                controls=[
                    ft.Text(
                        "Already have an account?",
                        color=MUTED_TEXT
                    ),

                    ft.TextButton(
                        content="Login",
                        on_click=login_click
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                wrap=True
            )
        ],

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=14,
        scroll=ft.ScrollMode.AUTO
    )

    # Create the main card
    register_card = create_screen_card(register_content)

    # Display the screen
    page.add(
        ft.SafeArea(
            content=ft.Row(
                controls=[register_card],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    )

    page.update()