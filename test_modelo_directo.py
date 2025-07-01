#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para verificar el modelo directamente
"""

import sys
import os

# Agregar el directorio actual al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Crear aplicación simple
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_modelo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Definir el modelo directamente aquí
class EmpleadoTest(db.Model):
    __tablename__ = 'empleados_test'
    
    # Campos básicos del empleado
    id = db.Column(db.Integer, primary_key=True)
    tipo_documento = db.Column(db.String(20))
    identificacion = db.Column(db.String(30), unique=True)
    nombre = db.Column(db.String(100), nullable=False)
    genero = db.Column(db.String(20))
    email = db.Column(db.String(100))
    estado_laboral = db.Column(db.String(30))
    fecha_ingreso = db.Column(db.Date)
    fecha_enganche = db.Column(db.Date)
    sueldo = db.Column(db.DECIMAL(12,2))
    codigo_empleado = db.Column(db.String(30))
    tipo_contrato = db.Column(db.String(50))
    cargo = db.Column(db.String(100))
    area_trabajo = db.Column(db.String(100))
    codigo_centro_costo = db.Column(db.String(30))
    centro_costo = db.Column(db.String(100))
    codigo_unidad = db.Column(db.String(30))
    nombre_unidad = db.Column(db.String(100))
    codigo_zona = db.Column(db.String(30))
    zona_economica = db.Column(db.String(100))
    linea_costo = db.Column(db.String(100))
    
    # Campos de dotación incluidos en el empleado
    dotacion_calzado = db.Column(db.String(10))
    dotacion_camisa = db.Column(db.String(10))
    dotacion_gorra = db.Column(db.String(10))
    dotacion_pantalon = db.Column(db.String(10))
    dotacion_proteccion = db.Column(db.String(10))
    dotacion_buso = db.Column(db.String(10))
    uniforme_dos_piezas = db.Column(db.String(10))
    genero_dotacion = db.Column(db.String(10))
    
    # Tallas
    talla_calzado = db.Column(db.String(10))
    talla_pantalon = db.Column(db.String(10))
    talla_camisa = db.Column(db.String(10))
    talla_buso = db.Column(db.String(10))
    
    # Observaciones
    observaciones_dotacion = db.Column(db.String(500))

with app.app_context():
    # Eliminar BD de prueba si existe
    if os.path.exists('test_modelo.db'):
        os.remove('test_modelo.db')
    
    # Crear tabla
    db.create_all()
    
    # Verificar columnas
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    columns = inspector.get_columns('empleados_test')
    
    print(f"✅ Tabla empleados_test creada con {len(columns)} columnas")
    print("📋 Todas las columnas:")
    for i, col in enumerate(columns, 1):
        print(f"  {i:2d}. {col['name']:<25} {col['type']}")
    
    # Verificar columnas críticas
    column_names = [col['name'] for col in columns]
    critical_columns = ['tipo_contrato', 'cargo', 'area_trabajo', 'centro_costo']
    
    print("\n🔍 Verificando columnas críticas:")
    for col in critical_columns:
        if col in column_names:
            print(f"  ✅ {col} - EXISTE")
        else:
            print(f"  ❌ {col} - NO EXISTE")

print("🎉 Verificación completada")
