"""
Script para recrear completamente el modelo y la base de datos
"""
import os
import sqlite3
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Configuración básica
app = Flask(__name__)
app.config['SECRET_KEY'] = 'tu-clave-secreta-aqui'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dotacion.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo actualizado
class Empleado(db.Model):
    __tablename__ = 'empleados'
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
    dotacion_calzado = db.Column(db.String(10))
    dotacion_camisa = db.Column(db.String(10))
    dotacion_gorra = db.Column(db.String(10))
    dotacion_pantalon = db.Column(db.String(10))
    dotacion_proteccion = db.Column(db.String(10))
    dotacion_buso = db.Column(db.String(10))
    uniforme_dos_piezas = db.Column(db.String(10))
    genero_dotacion = db.Column(db.String(10))
    talla_calzado = db.Column(db.String(10))
    talla_pantalon = db.Column(db.String(10))
    talla_camisa = db.Column(db.String(10))
    talla_buso = db.Column(db.String(10))
    observaciones_dotacion = db.Column(db.String(500))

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

def test_nuevo_modelo():
    with app.app_context():
        print("🔄 Recreando base de datos desde cero...")
        
        # Eliminar base de datos
        if os.path.exists('dotacion.db'):
            os.remove('dotacion.db')
            print("✅ Base de datos anterior eliminada")
        
        # Crear todas las tablas
        db.create_all()
        print("✅ Nuevas tablas creadas")
        
        # Probar crear un empleado
        empleado_test = Empleado(
            tipo_documento='CC',
            identificacion='987654321',
            nombre='Juan Pérez',
            genero='M',
            estado_laboral='Activo',
            tipo_contrato='Indefinido',
            cargo='Analista',
            area_trabajo='Administración',
            centro_costo='ADM001',
            dotacion_calzado='SI',
            talla_calzado='42',
            observaciones_dotacion='Empleado de prueba del nuevo modelo'
        )
        
        db.session.add(empleado_test)
        db.session.commit()
        print("✅ Empleado de prueba creado")
        
        # Verificar que funciona
        empleados = Empleado.query.all()
        print(f"✅ Empleados en BD: {len(empleados)}")
        
        for emp in empleados:
            print(f"   - {emp.nombre} ({emp.identificacion})")
            print(f"     Tipo contrato: {emp.tipo_contrato}")
            print(f"     Dotación calzado: {emp.dotacion_calzado}")
        
        print("🎉 Modelo nuevo funciona perfectamente")

if __name__ == "__main__":
    test_nuevo_modelo()
