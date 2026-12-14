from services.booking_service import BookingService

booking_service = BookingService()

new_booking = booking_service.create_booking(
    user_id=1,
    barber_id=2,
    hairstyle_id=1,
    services=["Dye","Fiber"],
    booking_date="2026-12-10",
    booking_time="10:30"
)

print("Booking saved and successfully!")
print(new_booking.to_dict())