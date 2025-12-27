from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class docente(db.Model):
    __tablename__ = "docentes"
    legajo=db.Column(db.String(15), primary_key=True) 
    nombre=db.Column(db.String(50), nullable=False)
    apellido=db.Column(db.String(50), nullable=False)
    dni=db.Column(db.Integer, nullable=False, unique=True)
    horarios=db.relationship('Horario', backref='docente_rel', lazy=True)

class horario(db.Model):
    __tablename__="horarios"
    id=db.Column(db.Integer, primary_key=True)
    docente_legajo=db.Column(db.String(15), db.ForeignKey('docentes.legajo'), nullable=False)
    materia=db.Column(db.String(50), nullable=False)
    dia=db.Column(db.Date, nullable=False)
    hora_inicio=db.Column(db.Time, nullable=False)
    hora_fin=db.Column(db.Time, nullable=False)

class asistencia(db.Model):
    __tablename__ = "asistencias"
    id=db.Column(db.Integer, primary_key=True)
    docente_legajo=db.Column(db.String(15), db.ForeignKey('docentes.legajo'), nullable=False)
    fecha=db.Column(db.Date, nullable=False)
    hora_registro=db.Column(db.Time, nullable=False)
    estado=db.Column(db.String(30))
    
class usuario(db.model, UserMixin):
    __tablename__="usuario"
    id=db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    rol = db.Column(db.String(20), default="admin")

    def setPassword(self,password):
        self.password_hash=generate_password_hash(password)

    def getPassword(self, password):
        return check_password_hash(self.password_hash, password)