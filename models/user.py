class User:
    def __init__(self,name,last_name,email,phone_number,username,password_hash,terms_accepted,user_id=None):
        self.name = name
        self.last_name = last_name
        self.email = email
        self.phone_number = phone_number
        self.username = username
        self.password_hash = password_hash
        self.terms_accepted = terms_accepted
        self.user_id = user_id

    def to_dict(self):

        return{
            "user_id": self.user_id,
            "name": self.name,
            "last_name": self.last_name,
            "email": self.email,
            "phone_number": self.phone_number,
            "username": self.username,
            "password_hash": self.password_hash,
            "terms_accepted": self.terms_accepted
        }    