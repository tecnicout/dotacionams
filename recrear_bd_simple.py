#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script simple para recrear la base de datos
"""

import os
import sys

# Eliminar base de datos existente
if os.path.exists('dotacion.db'):
    os.remove('dotacion.db')
    print("✅ Base de datos existente eliminada")

# Importar y crear la aplicación
from app import create_app, db

app = create_app()

with app.app_context():
    # Crear todas las tablas
    db.create_all()
    print("✅ Base de datos recreada con éxito")
    
    # Verificar las tablas creadas
    from sqlalchemy import inspect
    inspector = inspect(db.engine)
    
    tables = inspector.get_table_names()
    print(f"📊 Tablas creadas: {tables}")
    
    if 'empleados' in tables:
        columns = inspector.get_columns('empleados')
        print(f"📋 Tabla empleados tiene {len(columns)} columnas")
        
        # Mostrar todas las columnas
        print("📋 Columnas de la tabla empleados:")
        for i, col in enumerate(columns, 1):
            print(f"  {i:2d}. {col['name']:<25} {col['type']}")
        
        # Verificar columnas críticas
        column_names = [col['name'] for col in columns]
        critical_columns = ['tipo_contrato', 'cargo', 'area_trabajo', 'centro_costo']
        
        print("\n🔍 Verificando columnas críticas:")
        for col in critical_columns:
            if col in column_names:
                print(f"  ✅ {col} - EXISTE")
            else:
                print(f"  ❌ {col} - NO EXISTE")

print("🎉 Proceso completado")
