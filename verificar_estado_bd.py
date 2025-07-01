#!/usr/bin/env python3
"""
Verificar el estado de la base de datos después de la limpieza
"""

import sqlite3
import os
from datetime import datetime

def verificar_estado_bd():
    """Verifica el estado actual de la base de datos"""
    
    db_path = "dotacion.db"
    
    print("🔍 VERIFICACIÓN DE ESTADO DE BASE DE DATOS")
    print("=" * 45)
    print(f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Base de datos: {db_path}")
    print("=" * 45)
    
    if not os.path.exists(db_path):
        print("❌ La base de datos no existe")
        return False
    
    try:
        # Información del archivo
        file_size = os.path.getsize(db_path)
        print(f"📊 Información del archivo:")
        print(f"  Tamaño: {file_size:,} bytes ({file_size/1024:.1f} KB)")
        
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Listar todas las tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        print(f"\n📋 Tablas encontradas ({len(tables)}):")
        
        total_registros = 0
        
        for table in tables:
            table_name = table[0]
            try:
                cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cursor.fetchone()[0]
                total_registros += count
                
                if table_name in ['empleados', 'dotaciones']:
                    status = "🔴 CON DATOS" if count > 0 else "✅ VACÍA"
                    print(f"  📊 {table_name}: {count} registros {status}")
                else:
                    print(f"  📄 {table_name}: {count} registros")
                    
            except Exception as e:
                print(f"  ❌ {table_name}: Error - {e}")
        
        conn.close()
        
        print(f"\n📈 RESUMEN:")
        print(f"  Total de registros: {total_registros}")
        
        # Verificar si la BD está limpia para uso
        cursor = sqlite3.connect(db_path).cursor()
        cursor.execute("SELECT COUNT(*) FROM empleados")
        empleados = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM dotaciones")
        dotaciones = cursor.fetchone()[0]
        
        if empleados == 0 and dotaciones == 0:
            print(f"  Estado: ✅ LIMPIA (lista para nuevos datos)")
        else:
            print(f"  Estado: 🔴 CON DATOS (empleados: {empleados}, dotaciones: {dotaciones})")
        
        return True
        
    except Exception as e:
        print(f"❌ Error durante la verificación: {str(e)}")
        return False

if __name__ == "__main__":
    verificar_estado_bd()
