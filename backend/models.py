from extensions import db
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

# 定義課程資料表
class Course(db.Model):
    date: Mapped[str] = mapped_column(nullable=False)  # YYYY-MM-DD
    code: Mapped[str] = mapped_column(unique=True,  nullable=False, primary_key=True)
    name: Mapped[str]


# 定義學生資料表
class Student(db.Model):
    student_id = db.Column(db.String, nullable=False, primary_key=True)   # 學號
    name = db.Column(db.String, nullable=False)         # 姓名
    course_id = db.Column(db.String, nullable=False, default="") #之後要改 先來測試
    status = db.Column(db.String, default="absent")     # 出席狀態(預設 absent)


