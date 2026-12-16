from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Actividad(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    categoria = db.Column(db.String(50), default="general")  # general | gym | compras | estudio | importante
    dia_semana = db.Column(db.String(20), nullable=False)    # lunes .. domingo
    hora = db.Column(db.String(10), nullable=False)          # formato HH:MM, ej: "18:00"
    fecha_objetivo = db.Column(db.String(20), nullable=True) # formato YYYY-MM-DD
    es_recurrente = db.Column(db.Boolean, default=True)      # True = se repite cada semana; False = puntual
    minutos_aviso = db.Column(db.Integer, default=5)
    mensaje_aviso = db.Column(db.String(200), default="")
    estado = db.Column(db.String(20), default="pendiente")   # pendiente | cumplido | siguiente_semana
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)


class MateriaEstudio(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    minutos_meta_sesion = db.Column(db.Integer, default=50)
    clases = db.relationship("ClaseTema", backref="materia", lazy=True, order_by="ClaseTema.orden")
    entregas = db.relationship("EntregaTrabajo", backref="materia", lazy=True, order_by="EntregaTrabajo.fecha_limite")


class ClaseTema(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    materia_id = db.Column(db.Integer, db.ForeignKey("materia_estudio.id"), nullable=False)
    orden = db.Column(db.Integer, nullable=False, default=1)
    titulo = db.Column(db.String(150), nullable=False)
    completada = db.Column(db.Boolean, default=False)


class EntregaTrabajo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    materia_id = db.Column(db.Integer, db.ForeignKey("materia_estudio.id"), nullable=False)
    titulo = db.Column(db.String(150), nullable=False)
    fecha_limite = db.Column(db.String(30), nullable=False)
    entregado = db.Column(db.Boolean, default=False)