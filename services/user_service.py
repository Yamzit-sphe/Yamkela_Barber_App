
import json
import hashlib
import secrets

from pathlib import Path
from models.user import User


class UserService:

    def __init__(self):

        # Locate users.json
        self.file_path = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "users.json"
        )

    # Read users from JSON
    def get_users(self):

        if not self.file_path.exists():
            self.save_users([])

        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                users = json.load(file)

        except json.JSONDecodeError as error:
            raise ValueError(
                "The users.json file contains invalid JSON."
            ) from error

        if not isinstance(users, list):
            raise ValueError("The users.json file must contain a list.")

        return users

    # Save users to JSON
    def save_users(self, users):

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(users, file, indent=4)

    # Check whether a username already exists
    def username_exists(self, username):

        users = self.get_users()

        for user in users:

            if user["username"].casefold() == username.strip().casefold():
                return True

        return False

    # Hash a password before storing it
    def hash_password(self, password):

        salt = secrets.token_bytes(16)

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            600000
        )

        return (
            f"pbkdf2_sha256$600000$"
            f"{salt.hex()}${password_hash.hex()}"
        )

    # Verify a password against its stored hash
    def verify_password(self, password, stored_hash):

        try:

            algorithm, iterations, salt_hex, original_hash = (
                stored_hash.split("$")
            )

            if algorithm != "pbkdf2_sha256":
                return False

            salt = bytes.fromhex(salt_hex)

            new_hash = hashlib.pbkdf2_hmac(
                "sha256",
                password.encode("utf-8"),
                salt,
                int(iterations)
            )

            return secrets.compare_digest(
                new_hash.hex(),
                original_hash
            )

        except (ValueError, TypeError, AttributeError):
            return False

    # Register a new user
    def register_user(
        self,
        name,
        last_name,
        email,
        phone_number,
        username,
        password,
        terms_accepted
    ):

        if not terms_accepted:
            raise ValueError(
                "You must accept the terms and conditions."
            )

        if not all([
            name.strip(),
            last_name.strip(),
            email.strip(),
            phone_number.strip(),
            username.strip(),
            password
        ]):
            raise ValueError("Please complete all required fields.")

        if self.username_exists(username):
            raise ValueError("Username already exists.")

        users = self.get_users()

        # Generate the next user ID
        new_id = max(
            (user["user_id"] for user in users),
            default=0
        ) + 1

        # Hash the password
        password_hash = self.hash_password(password)

        # Create a User object
        new_user = User(
            user_id=new_id,
            name=name.strip(),
            last_name=last_name.strip(),
            email=email.strip(),
            phone_number=phone_number.strip(),
            username=username.strip(),
            password_hash=password_hash,
            terms_accepted=terms_accepted
        )

        # Convert the object into a dictionary
        users.append(new_user.to_dict())

        # Save the updated list
        self.save_users(users)

        return new_user

    # Authenticate a user
    def login_user(self, username, password):

        users = self.get_users()

        for user in users:

            if (
                user["username"].casefold()
                == username.strip().casefold()
            ):

                if self.verify_password(
                    password,
                    user["password_hash"]
                ):

                    # Do not return the password hash to the screen
                    return {
                        key: value
                        for key, value in user.items()
                        if key != "password_hash"
                    }

                return None

        return None

    # Reset a password using username and registered email
    def reset_password(self, username, email, new_password):

        if not username.strip() or not email.strip():
            raise ValueError(
                "Please enter your username and email address."
            )

        if len(new_password) < 8:
            raise ValueError(
                "Your new password must contain at least 8 characters."
            )

        users = self.get_users()

        for user in users:

            username_matches = (
                user["username"].casefold()
                == username.strip().casefold()
            )

            email_matches = (
                user["email"].casefold()
                == email.strip().casefold()
            )

            if username_matches and email_matches:

                # Generate a new password hash
                user["password_hash"] = self.hash_password(
                    new_password
                )

                self.save_users(users)

                return True

        raise ValueError(
            "The username and email address do not match our records."
        )
