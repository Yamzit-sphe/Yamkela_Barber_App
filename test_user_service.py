from services.user_service import UserService

#create UserService object
user_service = UserService()

#Register a new user

try:
    new_user = user_service.register_user(
        name="John",
        last_name="Smith",
        email="john@gmail.com",
        phone_number="0712345678",
        username="john123",
        password="MyStrongPassword123!",
        terms_accepted= True
    )

    print("Registration successful!")
    print(new_user.to_dict())

except ValueError as error:
    print("Registtration failed:",error)


#Test Login
logged_user = user_service.login_user(
    "john123",
    "MyStrongPassword123!"
)        

if logged_user:
    print("Login successful!")
    print(logged_user)

else:
    print("Invalid username or password.")    