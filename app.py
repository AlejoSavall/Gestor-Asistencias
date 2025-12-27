from flask import Flask, render_template, request
from datetime import datetime,date
from models import db, docente, horario, asistencia, usuario


app=Flask(__name__)
app.config.from_pyfile('config.py')
db.init_app(app)

@app.route('/')
def inicio():
    return render_template('inicio.html')