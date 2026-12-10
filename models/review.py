from peewee import Model, ForeignKeyField, DateTimeField, TextField, IntegerField, Check, AutoField
from .db import db
from .student import Student
from .lecture import Lecture


class Review(Model):
    # データの中で唯一のid、自動で生成される(主キー)、検索されやすい
    id = AutoField()
    student_id = ForeignKeyField(Student, backref="reviews")
    lecture_id = ForeignKeyField(Lecture, backref="reviews")
    rating = IntegerField(constraints=[Check("rating >= 1 AND rating <= 5")])
    difficulty = IntegerField(constraints=[Check("difficulty >= 1 AND difficulty <= 5")])
    comment = TextField(default="")
    review_date = DateTimeField()

    class Meta:
        database = db
