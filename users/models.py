from mongoengine import Document, StringField, EmailField, FileField

class User(Document):
    name = StringField(required=True)
    username = StringField(required=True, unique=True)
    email = EmailField(required=True, unique=True)
    password = StringField(required=True)
    discord_id = StringField()
    mobile = StringField()
    profilephoto = StringField()  # store media file path

    def get_full_name(self):
        return self.name
