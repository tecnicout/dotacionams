"""
Script de prueba para verificar el modelo actualizado
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app, db
from app.models import Empleado

def test_model():
    print("Probando el modelo actualizado...")
    with app.app_context():
        try:
            # Intentar consultar empleados
            empleados = Empleado.query.all()
            print(f"✅ Consulta exitosa. Empleados encontrados: {len(empleados)}")
            
            # Intentar crear un empleado de prueba
            test_empleado = Empleado(
                tipo_documento='CC',
                identificacion='12345678',
                nombre='Empleado de Prueba',
                genero='M',
                estado_laboral='Activo',
                tipo_contrato='Indefinido',
                cargo='Desarrollador',
                area_trabajo='TI',
                centro_costo='CC001',
                dotacion_calzado='SI',
                talla_calzado='42'
            )
            
            db.session.add(test_empleado)
            db.session.commit()
            print("✅ Empleado de prueba creado exitosamente")
            
            # Verificar que se guardó
            verificacion = Empleado.query.filter_by(identificacion='12345678').first()
            if verificacion:
                print(f"✅ Empleado verificado: {verificacion.nombre}")
                print(f"   Tipo contrato: {verificacion.tipo_contrato}")
                print(f"   Dotación calzado: {verificacion.dotacion_calzado}")
            
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            return False
    
    return True

if __name__ == "__main__":
    success = test_model()
    if success:
        print("🎉 Modelo actualizado funciona correctamente")
    else:
        print("🔧 Hay problemas con el modelo")
