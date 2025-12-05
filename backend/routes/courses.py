from flask import Blueprint, request
from extensions import db
from models import Course

courses_bp = Blueprint("courses", __name__, url_prefix="/courses")

@courses_bp.route("/list")
def course_list():
    date = request.args.get("date")
    if not date:
        return {"courses": []}  # 沒日期就回空
    courses = db.session.execute(db.select(Course).where(Course.date == date).order_by(Course.code)).scalars()
    return {"courses": [{"code": c.code, "name": c.name} for c in courses]}

@courses_bp.route("/create", methods=["POST"])
def course_create():
    data = request.json
    course = Course(date=data["date"], code=data["code"], name=data["name"])
    db.session.add(course)
    db.session.commit()
    return {"success": True}

@courses_bp.route("/<date>/<code>/delete", methods=["POST"])
def course_delete(date, code):

    course = db.session.execute(
        db.select(Course)
        .where(Course.date == date, Course.code == code)
    ).scalar_one_or_none()

    if not course:
        return {"success": False, "message": "Course not found"}, 404

    db.session.delete(course)
    db.session.commit()
    return {"success": True}
