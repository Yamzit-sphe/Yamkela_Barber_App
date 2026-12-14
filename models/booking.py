class Booking:
    def __init__(self,booking_id,user_id,barber_id,hairstyle_id,services,booking_date,booking_time,status):
        self.booking_id = booking_id
        self.user_id = user_id
        self.barber_id = barber_id
        self.hairstyle_id = hairstyle_id
        self.services = services
        self.booking_date = booking_date
        self.booking_time = booking_time
        self.status = status

    def to_dict(self):
        return{
            "booking_id": self.booking_id,
            "user_id": self.user_id,
            "barber_id": self.barber_id,
            "hairstyle_id": self.hairstyle_id,
            "services": self.services,
            "booking_date": self.booking_date,
            "booking_time": self.booking_time,
            "status": self.status

        }  