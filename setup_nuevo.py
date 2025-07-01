"""
Script simple para crear las tablas con la nueva estructura
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db

def create_tables():
    print("Creando tablas con nueva estructura...")
    with app.app_context():
        # Crear todas las tablas
        db.create_all()
        print("✓ Tablas creadas correctamente")
        
        # Verificar que las tablas existen
        inspector = db.inspect(db.engine)
        tables = inspector.get_table_names()
        print(f"Tablas encontradas: {tables}")
        
        # Verificar estructura de la tabla empleados
        empleados_columns = inspector.get_columns('empleados')
        print(f"Columnas en empleados: {[col['name'] for col in empleados_columns]}")

if __name__ == "__main__":
    create_tables()
