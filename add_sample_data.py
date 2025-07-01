"""
Script para agregar datos de ejemplo adicionales
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.models import Empleado, Dotacion

def add_sample_data():
    print("Agregando datos de ejemplo...")
    with app.app_context():
        # Verificar si ya hay datos
        if Empleado.query.count() > 1:
            print("Ya hay datos en la base. Saliendo...")
            return
        
        # Datos de ejemplo
        empleados_ejemplo = [
            {
                'tipo_documento': 'CC',
                'identificacion': '12345678',
                'nombre': 'Juan Pérez López',
                'genero': 'M',
                'email': 'juan.perez@empresa.com',
                'estado_laboral': 'Activo',
                'codigo_empleado': 'EMP001',
                'centro_costo': 'Administración',
                'codigo_centro_costo': 'CC001',
                'nombre_unidad': 'Oficina Central',
                'zona_economica': 'Zona Urbana',
                'sueldo': 2500000
            },
            {
                'tipo_documento': 'CC',
                'identificacion': '87654321',
                'nombre': 'María García Rodríguez',
                'genero': 'F',
                'email': 'maria.garcia@empresa.com',
                'estado_laboral': 'Activo',
                'codigo_empleado': 'EMP002',
                'centro_costo': 'Producción',
                'codigo_centro_costo': 'CC002',
                'nombre_unidad': 'Planta Norte',
                'zona_economica': 'Zona Industrial',
                'sueldo': 1800000
            },
            {
                'tipo_documento': 'TI',
                'identificacion': '11223344',
                'nombre': 'Carlos Martínez Silva',
                'genero': 'M',
                'email': 'carlos.martinez@empresa.com',
                'estado_laboral': 'Activo',
                'codigo_empleado': 'EMP003',
                'centro_costo': 'Administración',
                'codigo_centro_costo': 'CC001',
                'nombre_unidad': 'Oficina Central',
                'zona_economica': 'Zona Urbana',
                'sueldo': 2200000
            }
        ]
        
        for emp_data in empleados_ejemplo:
            empleado = Empleado(**emp_data)
            db.session.add(empleado)
            db.session.flush()  # Para obtener el ID
            
            # Agregar dotación de ejemplo
            dotacion = Dotacion(
                empleado_id=empleado.id,
                dotacion_calzado='BOTA SEGURIDAD NEGRA',
                dotacion_camisa='CAMISA MANGA LARGA ADMINISTRATIVA',
                dotacion_pantalon='PANTALON DRILL CAQUI',
                talla_calzado='40',
                talla_camisa='L',
                talla_pantalon='32',
                genero_dotacion=emp_data['genero']
            )
            db.session.add(dotacion)
        
        db.session.commit()
        print("✓ Datos de ejemplo agregados correctamente")
        print(f"Total empleados: {Empleado.query.count()}")
        print(f"Total dotaciones: {Dotacion.query.count()}")

if __name__ == "__main__":
    add_sample_data()
