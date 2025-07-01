"""
Script para agregar empleados con dotaciones específicas de prueba
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.models import Empleado, Dotacion

def add_dotacion_examples():
    print("Agregando empleados con dotaciones específicas...")
    with app.app_context():
        
        # Empleado de oficina
        empleado_oficina = Empleado(
            tipo_documento='CC',
            identificacion='55667788',
            nombre='Ana Rodríguez Oficina',
            genero='F',
            email='ana.oficina@empresa.com',
            estado_laboral='Activo',
            codigo_empleado='EMP005',
            centro_costo='Administración',
            codigo_centro_costo='CC001',
            nombre_unidad='Oficina Central',
            zona_economica='Zona Urbana',
            sueldo=2800000
        )
        db.session.add(empleado_oficina)
        db.session.flush()
        
        # Dotación para empleado de oficina
        dotacion_oficina = Dotacion(
            empleado_id=empleado_oficina.id,
            dotacion_calzado='ZAPATO DAMA STEFFI NEGRO',
            dotacion_camisa='CAMISA DAMA ADMIN LOGO SONORA/INSUMOS',
            dotacion_pantalon='PANTALON JEANS DAMA',
            dotacion_gorra='',
            dotacion_proteccion='',
            uniforme_dos_piezas='',
            talla_calzado='37',
            talla_camisa='M',
            talla_pantalon='30',
            genero_dotacion='F'
        )
        db.session.add(dotacion_oficina)
        
        # Empleado de producción
        empleado_produccion = Empleado(
            tipo_documento='CC',
            identificacion='99887766',
            nombre='Pedro González Producción',
            genero='M',
            email='pedro.produccion@empresa.com',
            estado_laboral='Activo',
            codigo_empleado='EMP006',
            centro_costo='Producción',
            codigo_centro_costo='CC002',
            nombre_unidad='Planta Norte',
            zona_economica='Zona Industrial',
            sueldo=2000000
        )
        db.session.add(empleado_produccion)
        db.session.flush()
        
        # Dotación para empleado de producción
        dotacion_produccion = Dotacion(
            empleado_id=empleado_produccion.id,
            dotacion_calzado='BOTA SEGURIDAD DAKAR',
            dotacion_camisa='CAMISA JEANS MANGA LARGA 6 ONZAS',
            dotacion_pantalon='PANTALON JEANS HOMBRE',
            dotacion_gorra='CAPUCHON CAQUI',
            dotacion_proteccion='TAPABOCAS EN TELA',
            uniforme_dos_piezas='',
            talla_calzado='42',
            talla_camisa='L',
            talla_pantalon='34',
            genero_dotacion='M'
        )
        db.session.add(dotacion_produccion)
        
        # Empleado de cafetería
        empleado_cafeteria = Empleado(
            tipo_documento='CC',
            identificacion='44556677',
            nombre='Laura Martínez Cafetería',
            genero='F',
            email='laura.cafeteria@empresa.com',
            estado_laboral='Activo',
            codigo_empleado='EMP007',
            centro_costo='Servicios',
            codigo_centro_costo='CC003',
            nombre_unidad='Cafetería Central',
            zona_economica='Zona Urbana',
            sueldo=1600000
        )
        db.session.add(empleado_cafeteria)
        db.session.flush()
        
        # Dotación para empleado de cafetería
        dotacion_cafeteria = Dotacion(
            empleado_id=empleado_cafeteria.id,
            dotacion_calzado='BOTA BLANCA CUERO SAFETY',
            dotacion_camisa='BATA BLANCA MANGA LARGA',
            dotacion_pantalon='PANTALON BLANCO DRIL',
            dotacion_gorra='COFIA EN MALLA',
            dotacion_proteccion='TAPABOCAS EN TELA',
            uniforme_dos_piezas='UNIFORMES CAFETERIA',
            talla_calzado='36',
            talla_camisa='S',
            talla_pantalon='28',
            genero_dotacion='F'
        )
        db.session.add(dotacion_cafeteria)
        
        db.session.commit()
        print("✓ Empleados con dotaciones específicas agregados correctamente")
        print(f"Total empleados: {Empleado.query.count()}")
        print(f"Total dotaciones: {Dotacion.query.count()}")

if __name__ == "__main__":
    add_dotacion_examples()
