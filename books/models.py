from mongoengine import Document, StringField, IntField, FloatField, BooleanField

class Book(Document):
    owner_username = StringField(required=True)
    title = StringField(required=True)
    author = StringField()
    category = StringField()
    genre = StringField()
    condition = StringField()
    price = FloatField()
    quantity = IntField(default=1)
    sold = BooleanField(default=False)
    image_url = StringField()
