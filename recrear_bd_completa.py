#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para recrear completamente la base de datos
con la estructura correcta del modelo Empleado
"""

import os
import sys

# Añadir el directorio actual al path para importar los módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def recrear_base_datos():
    """Recrea completamente la base de datos"""
    
    # Eliminar base de datos existente si existe
    if os.path.exists('dotacion.db'):
        os.remove('dotacion.db')
        print("✅ Base de datos existente eliminada")
    
    try:
        # Importar la aplicación Flask y los modelos
        from app import create_app, db
        from app.models import Empleado, Dotacion
        
        # Crear la aplicación
        app = create_app()
        
        with app.app_context():
            # Crear todas las tablas
            db.create_all()
            print("✅ Base de datos recreada con éxito")
            
            # Verificar que las tablas se crearon correctamente
            from sqlalchemy import inspect
            inspector = inspect(db.engine)
            
            # Verificar tabla empleados
            if inspector.has_table('empleados'):
                columns = inspector.get_columns('empleados')
                print(f"📊 Tabla 'empleados' creada con {len(columns)} columnas:")
                
                # Verificar columnas críticas
                column_names = [col['name'] for col in columns]
                critical_columns = ['tipo_contrato', 'cargo', 'area_trabajo', 'centro_costo']
                
                for col in critical_columns:
                    if col in column_names:
                        print(f"  ✅ {col}")
                    else:
                        print(f"  ❌ {col} - FALTA")
                
                print(f"\n📋 Todas las columnas:")
                for i, col in enumerate(columns, 1):
                    print(f"  {i:2d}. {col['name']:<25} {col['type']}")
            else:
                print("❌ No se pudo crear la tabla 'empleados'")
            
            # Verificar tabla dotaciones
            if inspector.has_table('dotaciones'):
                columns = inspector.get_columns('dotaciones')
                print(f"\n📊 Tabla 'dotaciones' creada con {len(columns)} columnas")
            else:
                print("❌ No se pudo crear la tabla 'dotaciones'")
        
        print("\n🎉 Base de datos recreada exitosamente")
        return True
        
    except Exception as e:
        print(f"❌ Error al recrear la base de datos: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🔧 Recreando base de datos...")
    print("=" * 50)
    recrear_base_datos()
