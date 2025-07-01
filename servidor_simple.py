"""
Aplicación Flask simplificada para probar el CSRF
"""
import os
import sys
import sqlite3
from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
import pandas as pd
import io
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dotacion.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
csrf = CSRFProtect(app)

# Modelo básico para probar
class Empleado(db.Model):
    __tablename__ = 'empleados'
    id = db.Column(db.Integer, primary_key=True)
    tipo_documento = db.Column(db.String(20))
    identificacion = db.Column(db.String(30), unique=True)
    nombre = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(20))
    estado_laboral = db.Column(db.String(30))

@app.route('/')
def index():
    return '<h1>Servidor funcionando</h1><a href="/empleados">Ver empleados</a>'

@app.route('/empleados')
def empleados():
    try:
        empleados = Empleado.query.all()
        return f'<h1>Empleados: {len(empleados)}</h1><a href="/test_csrf">Probar CSRF</a>'
    except Exception as e:
        return f'<h1>Error: {str(e)}</h1>'

@app.route('/test_csrf', methods=['GET', 'POST'])
def test_csrf():
    if request.method == 'POST':
        return '<h1>CSRF funcionando correctamente!</h1>'
    
    return '''
    <form method="POST">
        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}"/>
        <input type="text" name="test" placeholder="Texto de prueba">
        <button type="submit">Probar CSRF</button>
    </form>
    '''

if __name__ == '__main__':
    print("🚀 Iniciando servidor simplificado...")
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
