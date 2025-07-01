#!/usr/bin/env python3
"""
Script para limpiar datos de prueba y preparar el sistema para datos reales
"""

from app import app, db
from app.models import Empleado, Dotacion

def limpiar_datos_prueba():
    """Elimina todos los datos de prueba de la base de datos"""
    with app.app_context():
        try:
            # Mostrar estadísticas antes de la limpieza
            total_empleados = Empleado.query.count()
            total_dotaciones = Dotacion.query.count()
            
            print(f"📊 ESTADO ACTUAL:")
            print(f"   - Total empleados: {total_empleados}")
            print(f"   - Total dotaciones: {total_dotaciones}")
            
            if total_empleados == 0:
                print("✅ La base de datos ya está vacía.")
                return
            
            # Confirmar limpieza
            respuesta = input(f"\n❓ ¿Deseas eliminar TODOS los {total_empleados} empleados? (s/N): ")
            
            if respuesta.lower() not in ['s', 'si', 'sí', 'yes', 'y']:
                print("❌ Operación cancelada.")
                return
            
            # Eliminar datos
            print("\n🧹 Limpiando base de datos...")
            
            # Eliminar dotaciones primero (por foreign key)
            dotaciones_eliminadas = Dotacion.query.delete()
            print(f"   ✅ {dotaciones_eliminadas} dotaciones eliminadas")
            
            # Eliminar empleados
            empleados_eliminados = Empleado.query.delete()
            print(f"   ✅ {empleados_eliminados} empleados eliminados")
            
            # Confirmar cambios
            db.session.commit()
            
            print(f"\n🎉 LIMPIEZA COMPLETADA:")
            print(f"   - Empleados eliminados: {empleados_eliminados}")
            print(f"   - Dotaciones eliminadas: {dotaciones_eliminadas}")
            print(f"   - La base de datos está lista para datos reales")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error durante la limpieza: {str(e)}")

def verificar_estado():
    """Verifica el estado actual de la base de datos"""
    with app.app_context():
        total_empleados = Empleado.query.count()
        total_dotaciones = Dotacion.query.count()
        
        print(f"📊 ESTADO ACTUAL DE LA BASE DE DATOS:")
        print(f"   - Total empleados: {total_empleados}")
        print(f"   - Total dotaciones: {total_dotaciones}")
        
        if total_empleados > 0:
            print(f"\n👥 ÚLTIMOS 5 EMPLEADOS:")
            empleados = Empleado.query.order_by(Empleado.id.desc()).limit(5).all()
            for emp in empleados:
                dotacion_status = "✅ Con dotación" if emp.dotaciones else "⚠️ Sin dotación"
                print(f"   - {emp.nombre} ({emp.identificacion}) - {dotacion_status}")
        
        print(f"\n📋 INSTRUCCIONES PARA CARGA MASIVA:")
        print(f"   1. Accede a http://127.0.0.1:5000")
        print(f"   2. Haz clic en 'Carga Masiva'")
        print(f"   3. Descarga la plantilla Excel")
        print(f"   4. Llena la plantilla con datos reales")
        print(f"   5. Sube el archivo completado")

def mostrar_instrucciones():
    """Muestra instrucciones para usar el sistema con datos reales"""
    print(f"""
🎯 PREPARACIÓN PARA DATOS REALES

✅ SISTEMA LISTO PARA:
   • Carga masiva de empleados desde Excel
   • Registro individual con formularios completos
   • Gestión de dotaciones con listas desplegables
   • Edición y eliminación de registros
   • Estadísticas y reportes

📋 CAMPOS DISPONIBLES EN PLANTILLA EXCEL:
   • Datos personales: TipoDocumento, Identificacion, Nombre, Genero, Email
   • Datos laborales: EstadoLaboral, CodigoEmpleado, CodigoCentroCosto, etc.
   • Dotación: DotacionCalzado, DotacionCamisa, DotacionGorra, etc.
   • Tallas: TallaCalzado, TallaPantalon, TallaCamisa, GeneroDotacion

🔧 FUNCIONES DISPONIBLES:
   • ✏️ Editar empleados existentes
   • 🗑️ Eliminar empleados individuales
   • 📊 Ver estadísticas del sistema
   • 🧹 Limpiar todos los datos
   • 📥 Descargar plantilla con ejemplos
   • 📤 Carga masiva desde Excel

🚀 PRÓXIMOS PASOS:
   1. Ejecutar: python run.py
   2. Ir a: http://127.0.0.1:5000
   3. Descargar plantilla Excel
   4. Cargar datos reales
""")

if __name__ == '__main__':
    print("🛠️  PREPARACIÓN DEL SISTEMA PARA DATOS REALES")
    print("=" * 50)
    
    while True:
        print(f"\n📋 OPCIONES DISPONIBLES:")
        print(f"   1. Ver estado actual")
        print(f"   2. Limpiar datos de prueba")
        print(f"   3. Mostrar instrucciones")
        print(f"   4. Salir")
        
        opcion = input(f"\n🎯 Selecciona una opción (1-4): ")
        
        if opcion == '1':
            verificar_estado()
        elif opcion == '2':
            limpiar_datos_prueba()
        elif opcion == '3':
            mostrar_instrucciones()
        elif opcion == '4':
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Intenta de nuevo.")
