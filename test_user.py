from models.user import User
user1 = User(
    name="John",
    last_name="Smith",
    email="john@gmail.com",
    phone_number="0712345678",
    username="john123",
    password_hash="some_password_hash",
    terms_accepted=True
)

print(user1.name)
print(user1.email)
print(user1.username)

print(user1.to_dict())