#!/usr/bin/env python3
"""
Script para probar la funcionalidad de dotación
"""

from app import app, db
from app.models import Empleado, Dotacion

def test_crear_empleado_con_dotacion():
    with app.app_context():
        # Generar identificación única basada en timestamp
        import time
        identificacion_unica = f"TEST{int(time.time())}"
        
        # Crear un empleado de prueba
        empleado = Empleado(
            tipo_documento='CC',
            identificacion=identificacion_unica,
            nombre='Test Empleado Dotación',
            genero='M',
            email='test.dotacion@empresa.com',
            estado_laboral='Activo',
            codigo_empleado='TEST001',
            centro_costo='Centro de Pruebas'
        )
        
        db.session.add(empleado)
        db.session.flush()  # Para obtener el ID
        
        # Crear dotación asociada
        dotacion = Dotacion(
            empleado_id=empleado.id,
            dotacion_calzado='BOTA SEGURIDAD DAKAR',
            dotacion_camisa='CAMISA MANGA LARGA ADMINISTRATIVA',
            dotacion_gorra='GORRA VIGILANTE',
            dotacion_pantalon='PANTALON JEANS HOMBRE',
            dotacion_proteccion='TAPABOCAS EN TELA',
            talla_calzado='42',
            talla_pantalon='34',
            talla_camisa='L',
            genero_dotacion='M'
        )
        
        db.session.add(dotacion)
        db.session.commit()
        
        print(f"✅ Empleado creado: {empleado.nombre} (ID: {empleado.id})")
        print(f"✅ Dotación creada: {dotacion.id}")
        
        # Verificar la relación
        empleado_verificacion = Empleado.query.get(empleado.id)
        print(f"✅ Dotaciones del empleado: {len(empleado_verificacion.dotaciones)}")
        
        if empleado_verificacion.dotaciones:
            dot = empleado_verificacion.dotaciones[0]
            print(f"   - Calzado: {dot.dotacion_calzado} (Talla: {dot.talla_calzado})")
            print(f"   - Camisa: {dot.dotacion_camisa} (Talla: {dot.talla_camisa})")
            print(f"   - Pantalón: {dot.dotacion_pantalon} (Talla: {dot.talla_pantalon})")

def mostrar_estadisticas():
    with app.app_context():
        total_empleados = Empleado.query.count()
        total_dotaciones = Dotacion.query.count()
        empleados_con_dotacion = db.session.query(Empleado).join(Dotacion).count()
        
        print(f"\n📊 Estadísticas del Sistema:")
        print(f"   - Total empleados: {total_empleados}")
        print(f"   - Total dotaciones: {total_dotaciones}")
        print(f"   - Empleados con dotación: {empleados_con_dotacion}")

if __name__ == '__main__':
    print("🧪 Probando funcionalidad de dotación...")
    test_crear_empleado_con_dotacion()
    mostrar_estadisticas()
    print("✅ Prueba completada!")
