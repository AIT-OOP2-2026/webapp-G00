from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .student import Student
from .lecture import Lecture


class Order(Model):
    student = ForeignKeyField(Student, backref="reviews")
    lecture = ForeignKeyField(Lecture, backref="reviews")
    order_date = DateTimeField()

    class Meta:
        database = db
