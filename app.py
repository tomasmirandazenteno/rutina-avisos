from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return "¡Rutina & Avisos está corriendo!"


if __name__ == "__main__":
    app.run(debug=True)