from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .student import Student
from .lecture import Lecture


class Review(Model):
    student = ForeignKeyField(Student, backref="reviews")
    lecture = ForeignKeyField(Lecture, backref="reviews")
    review_date = DateTimeField()

    class Meta:
        database = db
