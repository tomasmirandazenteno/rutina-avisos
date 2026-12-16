import os
from flask import Flask
from models import db

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "rutina.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def inicio():
    return "¡Rutina & Avisos está corriendo con base de datos lista!"


if __name__ == "__main__":
    app.run(debug=True)