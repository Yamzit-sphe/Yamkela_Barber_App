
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

def show_login_screen(
    page,
    on_register=None,
    on_login_success=None
):

    user_service = UserService()

    # Apply the shared design
    page.bgcolor = BACKGROUND
    page.padding = 20

    # Username field
    username_field = ft.TextField(
        label="Username",
        hint_text="Enter your username",
        prefix_icon=ft.Icons.PERSON,
        width=450
    )

    # Password field
    password_field = ft.TextField(
        label="Password",
        hint_text="Enter your password",
        password=True,
        can_reveal_password=True,
        prefix_icon=ft.Icons.LOCK,
        width=450
    )

    # Remember me
    remember_checkbox = ft.Checkbox(
        label="Remember me",
        value=False
    )

    # Login feedback
    message = ft.Text(
        size=14,
        weight=ft.FontWeight.BOLD
    )

    # Login button functionality
    def login_click(e):

        username = (username_field.value or "").strip()

        # Do not strip passwords
        password = password_field.value or ""

        if not username or not password:

            message.value = "Please enter your username and password."
            message.color = ERROR

            page.update()
            return

        try:

            logged_user = user_service.login_user(
                username,
                password
            )

            if logged_user:

                message.value = "Login successful!"
                message.color = SUCCESS

                page.update()

                # Pass the logged-in user to main.py
                if on_login_success:
                    page.clean()
                    on_login_success(logged_user)

            else:

                message.value = "Invalid username or password."
                message.color = ERROR

                page.update()

        except (ValueError, OSError) as error:

            print("Login error:", error)

            message.value = "Unable to complete login. Please try again."
            message.color = ERROR

            page.update()

    # Navigate to Register
    def register_click(e):

        if on_register:

            page.clean()
            on_register()

        else:

            message.value = "Registration navigation is not connected."
            message.color = ERROR

            page.update()

    # Forgot password fields
    reset_username = ft.TextField(
        label="Username",
        hint_text="Enter your username",
        prefix_icon=ft.Icons.PERSON,
        width=350
    )

    reset_email = ft.TextField(
        label="Registered Email",
        hint_text="Enter your registered email",
        prefix_icon=ft.Icons.EMAIL,
        width=350
    )

    new_password = ft.TextField(
        label="New Password",
        hint_text="Enter your new password",
        password=True,
        can_reveal_password=True,
        width=350
    )

    confirm_password = ft.TextField(
        label="Confirm Password",
        hint_text="Confirm your new password",
        password=True,
        can_reveal_password=True,
        width=350
    )

    reset_message = ft.Text()

    # Reset password functionality
    def reset_password_click(e):

        username = (reset_username.value or "").strip()
        email = (reset_email.value or "").strip()

        password = new_password.value or ""
        confirm = confirm_password.value or ""

        if not username or not email or not password or not confirm:

            reset_message.value = "Please complete all fields."
            reset_message.color = ERROR

            page.update()
            return

        if password != confirm:

            reset_message.value = "Your passwords do not match."
            reset_message.color = ERROR

            page.update()
            return

        try:

            user_service.reset_password(
                username=username,
                email=email,
                new_password=password
            )

            reset_message.value = "Password updated successfully!"
            reset_message.color = SUCCESS

            page.update()

            # Close the dialog after a successful reset
            page.pop_dialog()

            # Clear the reset fields
            reset_username.value = ""
            reset_email.value = ""
            new_password.value = ""
            confirm_password.value = ""

            message.value = "Password updated. You can now log in."
            message.color = SUCCESS

            page.update()

        except ValueError as error:

            reset_message.value = str(error)
            reset_message.color = ERROR

            page.update()

        except OSError as error:

            print("Password reset error:", error)

            reset_message.value = "Unable to update your password."
            reset_message.color = ERROR

            page.update()

    # Open Forgot Password dialog
    def forgot_password_click(e):

        reset_dialog = ft.AlertDialog(
            modal=True,

            title=ft.Text(
                "Reset Your Password",
                weight=ft.FontWeight.BOLD
            ),

            content=ft.Column(
                controls=[
                    ft.Text(
                        "Enter your registered account details."
                    ),

                    reset_username,
                    reset_email,
                    new_password,
                    confirm_password,
                    reset_message
                ],
                tight=True,
                scroll=ft.ScrollMode.AUTO
            ),

            actions=[
                ft.TextButton(
                    content="Cancel",
                    on_click=lambda e: page.pop_dialog()
                ),

                ft.Button(
                    content="Reset Password",
                    bgcolor=ACCENT,
                    color=BACKGROUND,
                    on_click=reset_password_click
                )
            ]
        )

        page.show_dialog(reset_dialog)

    # Main login screen
    login_content = ft.Column(
        controls=[

            

            ft.Text(
                "Welcome Back",
                size=30,
                weight=ft.FontWeight.BOLD,
                color=TEXT_COLOR
            ),

            ft.Text(
                "Barber Booking System",
                size=16,
                color=MUTED_TEXT
            ),

            ft.Divider(color="#292E33"),

            username_field,
            password_field,

            ft.Row(
                controls=[
                    remember_checkbox,

                    ft.TextButton(
                        content="Forgot Password?",
                        on_click=forgot_password_click
                    )
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                wrap=True
            ),

            message,

            ft.Button(
                content="Login",
                #icon=ft.Icons.LOGIN,
                bgcolor=ACCENT,
                color=BACKGROUND,
                width=450,
                on_click=login_click
            ),

            ft.Row(
                controls=[
                    ft.Text(
                        "Don't have an account?",
                        color=MUTED_TEXT
                    ),

                    ft.TextButton(
                        content="Register",
                        on_click=register_click
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                wrap=True
            )

        ],

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=18,
        tight=True
    )

    # Create the main card
    login_card = create_screen_card(login_content)

    # Display Login
    page.add(
        ft.SafeArea(
            content=ft.Row(
                controls=[login_card],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    )

    page.update()