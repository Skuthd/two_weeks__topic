from flask import Blueprint, request, jsonify
from extensions import db
from models import Student

students_bp = Blueprint('students', __name__, url_prefix="/students")

@students_bp.route('/list', methods=['GET'])
def student_list():
    students = Student.query.all()
    data = []
    for s in students:
        data.append({
            'student_id': s.student_id,
            'name': s.name,
            'status': s.status
        })
    
    return jsonify({'success': True, 'students': data})


# 學生新增
@students_bp.route("/create", methods=["POST"])
def student_create():
    data = request.json
    student = Student(student_id=data["student_id"], name=data["name"]) # 之後要改COURSE ID="" 可刪除現在先測試
    db.session.add(student)
    db.session.commit()
    return {"success": True}

# 學生刪除
@students_bp.route("/<student_id>/delete", methods=["POST"])
def student_delete(student_id):
    student = db.get_or_404(Student, student_id)
    db.session.delete(student)
    db.session.commit()
    return {"success": True}

# 狀態切換 (absent/present)
@students_bp.route("/<student_id>/toggle", methods=["POST"])
def toggle_student_status(student_id):
    student = db.get_or_404(Student, student_id)
    student.status = "present" if student.status == "absent" else "absent"
    db.session.commit()
    return {"success": True, "new_status": student.status}

