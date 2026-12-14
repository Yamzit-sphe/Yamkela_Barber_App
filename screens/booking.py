import flet as  ft
import json

from pathlib import Path
from datetime import datetime, time

from services.booking_service import BookingService

# Read the barber and hairstyle from JSON
def load_catalog(filename,id_field):

    file_path = (
        Path(__file__).resolve().parent.parent
        /"data"
        /filename
    )
    with open(file_path, "r", encoding="utf-8") as file:
        records = json.load(file)

    return[
        ft.DropdownOption(
            key=str(record[id_field]),
            text=record["name"]
        )
        for record in records
    ] 

def show_bookings_screen(page, logged_user,on_logout=None):
    # Create the booking service
    booking_service = BookingService()

    # Get the logged-in user's details
    user_name = logged_user.get("name","Customer")
    user_id = logged_user.get("user_id")

    # Load dropdown option from JSON
    try:
        barber_options = load_catalog("barbers.json","barber_id")
        hairstyle_options = load_catalog("hairstyles.json","hairstyle_id")

    except(OSError,ValueError,KeyError,TypeError) as error:
        print("Could not load booking options",error)
        barber_options =[]
        hairstyle_options =[]
    # Store selected  date and time    
    booking_date = None
    booking_time = None


    # Barber dropdown
    barber_dropdown = ft.Dropdown(
        label = "Select your Hairstyle",
        hint_text="Choose your barber",
        options= barber_options
    ) 

    #Hairstyle dropdown
    hairstyle_dropdown = ft.Dropdown(
        label = "Select your dropdown",
        hint_text = "Choose your hairstyle",
        options = hairstyle_options
    )

    #Additional
    dye_checkbox = ft.Checkbox(label="Dye", value=False)
    fiber_checkbox = ft.Checkbox(label="Fiber",value=False)
    frontal_checkbox = ft.Checkbox(label="Frontal", value=False)
    wiggie_checkbox = ft.Checkbox(label="Wiggie",value=False)

    #Date and time display
    selected_date = ft.Text(
        "No date selected",
        color="#D6D6D6"
    ) 

    selected_time = ft.Text(
        "No time selected",
        color="#D6D6D6"
    ) 

    #Display message
    message =  ft.Text()


    # Date picker event
    def date_changed(e):
        nonlocal booking_date
        print("DatePicker value:",repr(date_picker.value))

        if date_picker.value:
            # Cornvert the UTC date to your computer's local timezone
            local_date = date_picker.value.astimezone()

            # Store the correct local date
            booking_date = local_date.strftime("%Y-%m-%d")

            #Display the correct date
            selected_date.value = local_date.strftime("%d %B %Y")

           
            """selected_date.value=(
                date_picker.value.strftime("%d %B %Y")
            )"""

            page.update()

    #Time picker event
    def time_changed(e):
        nonlocal booking_time

        if time_picker.value:
            booking_time = time_picker.value.strftime("%H:%M")  

            selected_time.value = booking_time

            page.update() 

    # Get today's date, starting at midnight
    today= datetime.now().replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0
    )             

    #Creating DatePicker AFTER defining date_changed
    date_picker = ft.DatePicker(
        first_date=today,
        last_date=datetime(datetime.now().year +1,12,31),
        on_change=date_changed
    )

    #Creating TimePicker After defining time_changed
    time_picker = ft.TimePicker(
        value=time(hour=9,minute=0),
        hour_format=ft.TimePickerHourFormat.H24,
        on_change=time_changed
    )

    #Submit booking
    def submit_booking(e):

        if not user_id:
            message.value="Unable to identify the looged-in customer."
            message.color = "#FF6B6B"

        elif not barber_dropdown.value:
            message.value="Please select a barber."
            message.color = "#FF6B6B"

        elif not hairstyle_dropdown.value:
            message.value = "Please select the hairstyle"
            message.color = "#FF6B6B"

        elif not booking_date:
            message.value = "Please select an appointment date."
            message.color = "#FF6B6B"

        elif not booking_time:
            message.value = "Please select an apointment time"
            message.value = "#FF6B6B" 

        else:
            appointment = datetime.strptime(
                f"{booking_date} {booking_time}",
                "%Y-%m-%d %H:%M"
            )   

            if appointment <= datetime.now():
                message.value = "Please select a further appointment time"
                message.color ="#FF6B6B"

            else:
                #Collect selected additional service
                selected_service = []

                if dye_checkbox.value:
                    selected_service.append("Dye")

                if fiber_checkbox.value:
                    selected_service.append("Fiber")

                if frontal_checkbox.value:
                    selected_service.append("Frontal")

                if wiggie_checkbox.value:
                    selected_service.append("Wiggie")   

                try:
                    #save the booking using BookingServise  
                    new_booking = booking_service.create_booking(
                        user_id=int(user_id),
                        barber_id=int(barber_dropdown.value),
                        hairstyle_id=int(hairstyle_dropdown.value),
                        services=selected_service,
                        booking_date=booking_date,
                        booking_time=booking_time
                    ) 

                    message.value=(
                        f"Booking #{new_booking.booking_id}"
                        "saved successfully!"
                    ) 

                    message.color = "#69D391"

                except(OSError, ValueError,KeyError,TypeError) as error:
                    message.value =(
                        "We could not save your booking.Please try again"
                    )  
                    message.color = "#FF6B6B"
        page.update() 

    def cancel_booking(e):
        nonlocal booking_date, booking_time

        barber_dropdown.value = None
        hairstyle_dropdown.value = None

        dye_checkbox.value = False
        fiber_checkbox.value = False
        frontal_checkbox.value = False
        wiggie_checkbox.value = False

        booking_date = None
        booking_time = None

        selected_date.value = "No date selected"
        selected_time.value = "No time selected"

        message.value = "Booking form cleared."
        message.color = "#D6D6D6"

        page.update()

    #Sign out
    def sign_out(e):

        page.clean()

        if on_logout:
            on_logout()

        else:
            page.add(
                ft.Text("You have signed out successfully.")
            )                                                  

    #Reusable section container
    def booking_section(title, content):

        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Text(
                        title,
                        size=17,
                        weight=ft.FontWeight.BOLD,
                        color="#E8B65A"
                    ),
                    content
                ],
                spacing=12
            ),
            bgcolor="#292E33",
            padding=18,
            border_radius=16,
            width=580
        )
    # Page background
    page.bgcolor = "#171A1D"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    # Main booking card
    booking_card = ft.Container(
        content=ft.Column(
            controls=[

                # Header
                ft.Text(
                    "Book Your Appointment",
                    size=27,
                    weight=ft.FontWeight.BOLD,
                    color="#FFFFFF"
                ),
                ft.Text(
                    f"Welcome,{user_name}!",
                    size=16,
                    color="#C5C5C5"
                ),

                ft.Divider(color="#444B50"),

                #Baber section
                booking_section(
                    "Choose Your Barber",
                    barber_dropdown
                ),
                # Hairsyle section
                booking_section(
                    "Choose Your Hairstyle",
                    hairstyle_dropdown
                ),

                # Additional services section
                booking_section(
                    "Additional Services",
                    ft.Column(
                        controls=[
                            ft.Row(
                                controls=[
                                    dye_checkbox,
                                    fiber_checkbox
                                ]
                            ),
                            ft.Row(
                                controls=[
                                    frontal_checkbox,
                                    wiggie_checkbox
                                ]
                            )
                        ]
                    )
                ),
                # Appointment date section
                booking_section(
                    "Appontment Date",
                    ft.Column(
                        controls=[
                            ft.Button(
                                content="Select Date",
                                icon=ft.Icons.CALENDAR_MONTH,
                                on_click=lambda e:page.show_dialog(date_picker)
                            ),
                            selected_date
                        ]
                    )
                ),
                #Appointment time section
                booking_section(
                    "Appointment Time",
                    ft.Column(
                        controls=[
                            ft.Button(
                                content="Select Time",
                                icon=ft.Icons.ACCESS_TIME,
                                on_click=lambda e:page.show_dialog(time_picker)
                            ),
                            selected_time
                        ]
                    )
                ),
                #status message
                message,

                # Action button
                ft.Row(
                    controls=[
                        ft.Button(
                            content="Confirm Booking",
                            on_click=submit_booking
                        ),
                        ft.Button(
                            content="Cancel",
                            on_click=cancel_booking
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    wrap=True
                ),
                ft.TextButton(
                    content="Sign Out",
                    on_click = sign_out
                )
            ],
            horizontal_alignment = ft.CrossAxisAlignment.CENTER,
            spacing=18,
            scroll=ft.ScrollMode.AUTO
        ),
        bgcolor="#202428",
        padding=25,
        border_radius=22,
        width=630
    )
    # Display the screen
    page.add(
        ft.SafeArea(
            content=ft.Row(
                controls=[booking_card],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    )
    page.update()

