#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Modelos de base de datos para el sistema de dotación
"""

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship

# Esta instancia será inicializada desde app/__init__.py
db = SQLAlchemy()

class Empleado(db.Model):
    __tablename__ = 'empleados'
    
    # Campos básicos del empleado
    id = Column(Integer, primary_key=True)
    tipo_documento = Column(String(20))
    identificacion = Column(String(30), unique=True)
    nombre = Column(String(100), nullable=False)
    genero = Column(String(20))
    email = Column(String(100))
    estado_laboral = Column(String(30))
    fecha_ingreso = Column(Date)
    fecha_enganche = Column(Date)
    sueldo = Column(DECIMAL(12,2))
    codigo_empleado = Column(String(30))
    tipo_contrato = Column(String(50))
    cargo = Column(String(100))
    area_trabajo = Column(String(100))
    codigo_centro_costo = Column(String(30))
    centro_costo = Column(String(100))
    codigo_unidad = Column(String(30))
    nombre_unidad = Column(String(100))
    codigo_zona = Column(String(30))
    zona_economica = Column(String(100))
    linea_costo = Column(String(100))
    
    # Campos de dotación incluidos en el empleado
    dotacion_calzado = Column(String(10))
    dotacion_camisa = Column(String(10))
    dotacion_gorra = Column(String(10))
    dotacion_pantalon = Column(String(10))
    dotacion_proteccion = Column(String(10))
    dotacion_buso = Column(String(10))
    uniforme_dos_piezas = Column(String(10))
    genero_dotacion = Column(String(10))
    
    # Tallas
    talla_calzado = Column(String(10))
    talla_pantalon = Column(String(10))
    talla_camisa = Column(String(10))
    talla_buso = Column(String(10))
    
    # Observaciones
    observaciones_dotacion = Column(String(500))
    
    # Relaciones
    dotaciones = relationship('Dotacion', backref='empleado', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Empleado {self.nombre}>'

class Dotacion(db.Model):
    __tablename__ = 'dotaciones'
    
    id = Column(Integer, primary_key=True)
    empleado_id = Column(Integer, ForeignKey('empleados.id'))
    dotacion_calzado = Column(String(100))
    dotacion_camisa = Column(String(100))
    dotacion_gorra = Column(String(100))
    dotacion_pantalon = Column(String(100))
    dotacion_proteccion = Column(String(100))
    uniforme_dos_piezas = Column(String(100))
    talla_calzado = Column(String(10))
    talla_pantalon = Column(String(10))
    talla_camisa = Column(String(10))
    genero_dotacion = Column(String(10))

    def __repr__(self):
        return f'<Dotacion {self.id}>'
