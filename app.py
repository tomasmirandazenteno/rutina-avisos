from datetime import date
import os
from flask import Flask, redirect, render_template, request, url_for
from models import Actividad, db

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "rutina.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

DIAS_ES = [
    "lunes",
    "martes",
    "miercoles",
    "jueves",
    "viernes",
    "sabado",
    "domingo",
]


@app.route("/")
def inicio():
    actividades = Actividad.query.order_by(Actividad.fecha_objetivo.asc(), Actividad.hora.asc()).all()
    hoy = date.today()
    actividades_json = [
        {
            "id": a.id,
            "titulo": a.titulo,
            "fecha_objetivo": a.fecha_objetivo,
            "dia_semana": a.dia_semana,
            "hora": a.hora,
            "es_recurrente": a.es_recurrente,
            "estado": a.estado,
        }
        for a in actividades
    ]
    return render_template(
        "index.html",
        actividades=actividades,
        fecha_hoy=hoy.isoformat(),
        dia_hoy=DIAS_ES[hoy.weekday()],
        actividades_json=actividades_json,
    )


@app.route("/actividades", methods=["POST"])
def crear_actividad():
    hoy_str = date.today().isoformat()
    titulo = request.form.get("titulo", "").strip()
    fecha_input = request.form.get("fecha_objetivo", "").strip()

    if not fecha_input or fecha_input < hoy_str:
        fecha_objetivo = hoy_str
    else:
        fecha_objetivo = fecha_input

    fecha_dt = date.fromisoformat(fecha_objetivo)
    dia_semana = DIAS_ES[fecha_dt.weekday()]
    hora = request.form.get("hora", "18:00")
    categoria = request.form.get("categoria", "general")
    minutos_aviso = int(request.form.get("minutos_aviso", 5) or 5)
    mensaje_aviso = request.form.get("mensaje_aviso", "").strip()
    es_recurrente = "es_recurrente" in request.form

    if titulo:
        nueva = Actividad(
            titulo=titulo,
            dia_semana=dia_semana,
            hora=hora,
            fecha_objetivo=fecha_objetivo,
            categoria=categoria,
            minutos_aviso=minutos_aviso,
            mensaje_aviso=mensaje_aviso,
            es_recurrente=es_recurrente,
            estado="pendiente",
        )
        db.session.add(nueva)
        db.session.commit()

    return redirect(url_for("inicio"))


@app.route("/actividades/<int:actividad_id>/estado", methods=["POST"])
def cambiar_estado(actividad_id):
    actividad = Actividad.query.get_or_404(actividad_id)
    nuevo_estado = request.form.get("estado")
    if nuevo_estado in {"pendiente", "cumplido", "siguiente_semana"}:
        actividad.estado = nuevo_estado
        db.session.commit()
    return redirect(url_for("inicio"))


@app.route("/actividades/<int:actividad_id>/eliminar", methods=["POST"])
def eliminar_actividad(actividad_id):
    actividad = Actividad.query.get_or_404(actividad_id)
    db.session.delete(actividad)
    db.session.commit()
    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)