#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modelos de base de datos
"""

from app import db

class Empleado(db.Model):
    __tablename__ = 'empleados'
    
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
    
    # Relaciones
    dotaciones = db.relationship('Dotacion', backref='empleado', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Empleado {self.nombre}>'

class Dotacion(db.Model):
    __tablename__ = 'dotaciones'
    
    id = db.Column(db.Integer, primary_key=True)
    empleado_id = db.Column(db.Integer, db.ForeignKey('empleados.id'))
    dotacion_calzado = db.Column(db.String(100))
    dotacion_camisa = db.Column(db.String(100))
    dotacion_gorra = db.Column(db.String(100))
    dotacion_pantalon = db.Column(db.String(100))
    dotacion_proteccion = db.Column(db.String(100))
    uniforme_dos_piezas = db.Column(db.String(100))
    talla_calzado = db.Column(db.String(10))
    talla_pantalon = db.Column(db.String(10))
    talla_camisa = db.Column(db.String(10))
    genero_dotacion = db.Column(db.String(10))

    def __repr__(self):
        return f'<Dotacion {self.id}>'
