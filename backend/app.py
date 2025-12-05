from flask import Flask
from extensions import db
import routes  # 只 import routes/__init__.py

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///courses.db"
db.init_app(app)

with app.app_context():
    db.create_all() # 建立 Course 與 Student 兩個資料表


# 註冊 Blueprint
app.register_blueprint(routes.courses_bp)
app.register_blueprint(routes.students_bp)

if __name__ == "__main__":
    app.run(debug=True)
