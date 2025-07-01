"""
Script para crear las tablas directamente usando SQLAlchemy
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.models import Empleado, Dotacion

def create_tables():
    print("Creando tablas usando SQLAlchemy...")
    with app.app_context():
        # Crear todas las tablas
        db.create_all()
        print("✓ Tablas creadas correctamente")
        
        # Verificar que las tablas existen
        inspector = db.inspect(db.engine)
        tables = inspector.get_table_names()
        print(f"Tablas encontradas: {tables}")
        
        # Crear algunos datos de prueba si no existen
        if Empleado.query.count() == 0:
            empleado_prueba = Empleado(
                tipo_documento='CC',
                identificacion='123456789',
                nombre='Empleado de Prueba',
                genero='M',
                email='test@ejemplo.com',
                estado_laboral='Activo',
                centro_costo='Administración'
            )
            db.session.add(empleado_prueba)
            db.session.commit()
            print("✓ Datos de prueba agregados")

if __name__ == "__main__":
    create_tables()
