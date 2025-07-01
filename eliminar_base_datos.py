#!/usr/bin/env python3
"""
Script para eliminar completamente la base de datos
"""

import os
from datetime import datetime

def eliminar_base_datos():
    """Elimina completamente el archivo de base de datos"""
    
    db_path = "dotacion.db"
    
    print("🗑️ ELIMINACIÓN COMPLETA DE BASE DE DATOS")
    print("=" * 45)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Archivo: {db_path}")
    print("=" * 45)
    
    if not os.path.exists(db_path):
        print("ℹ️ El archivo de base de datos no existe")
        return True
    
    try:
        # Obtener tamaño del archivo
        file_size = os.path.getsize(db_path)
        
        print(f"📊 Información del archivo:")
        print(f"  Tamaño: {file_size:,} bytes ({file_size/1024:.1f} KB)")
        print(f"  Ruta completa: {os.path.abspath(db_path)}")
        
        # Eliminar el archivo
        os.remove(db_path)
        
        # Verificar eliminación
        if not os.path.exists(db_path):
            print(f"\n✅ ARCHIVO ELIMINADO EXITOSAMENTE")
            print(f"   - {file_size:,} bytes liberados")
            return True
        else:
            print(f"\n❌ ERROR: El archivo aún existe")
            return False
            
    except Exception as e:
        print(f"❌ Error durante la eliminación: {str(e)}")
        return False

if __name__ == "__main__":
    print("⚠️ ADVERTENCIA: Esta acción eliminará completamente la base de datos")
    print("   - Se perderá toda la estructura de tablas")
    print("   - Se perderán todos los datos")
    print("   - Será necesario recrear la base de datos desde cero")
    print()
    
    respuesta = input("¿Está seguro de que desea continuar? (escriba 'ELIMINAR' para confirmar): ")
    
    if respuesta.upper() == 'ELIMINAR':
        exito = eliminar_base_datos()
        if exito:
            print("\n🎉 PROCESO COMPLETADO")
            print("💡 Para usar el sistema nuevamente, ejecute: python setup_db.py")
        else:
            print("\n❌ PROCESO FALLÓ")
    else:
        print("❌ Operación cancelada")
