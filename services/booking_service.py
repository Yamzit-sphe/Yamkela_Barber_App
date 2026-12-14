import json
from pathlib import Path
from models.booking import Booking

class BookingService:
    def __init__(self):
        self.file_path =(
            Path(__file__).resolve().parent.parent
            /"data"
            /"bookings.json"
        )
    #Read all bookings from JSON
    def get_bookings(self):
        if not self.file_path.exists():
            self.save_bookings([])


        with open(self.file_path, "r",encoding="utf-8") as file:
            bookings = json.load(file)

        return bookings

    #Save booking to JSON
    def save_bookings(self,bookings):

        with open(self.file_path,"w",encoding="utf-8") as file:
            json.dump(bookings, file, indent=4)

    #Create a new booking
    def create_booking(self,user_id,barber_id,hairstyle_id,services,booking_date,booking_time):
        bookings = self.get_bookings()

        new_id = max(
            (booking["booking_id"] for booking in bookings ),
            default=0
        ) +1

        new_booking = Booking(
            booking_id=new_id,
            user_id=user_id,
            barber_id = barber_id,
            hairstyle_id=hairstyle_id,
            services=services,
            booking_date=booking_date,
            booking_time=booking_time,
            status="Pending"
        )

        bookings.append(new_booking.to_dict())

        self.save_bookings(bookings)

        return new_booking                        