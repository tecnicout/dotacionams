"""
Script para probar la funcionalidad de descarga de plantilla
"""
import requests
import pandas as pd
from datetime import datetime

def test_plantilla_download():
    """Probar la descarga de plantilla"""
    url = "http://127.0.0.1:5000/descargar_plantilla"
    
    try:
        print("Probando descarga de plantilla...")
        response = requests.get(url)
        
        if response.status_code == 200:
            print("✓ Respuesta exitosa del servidor")
            
            # Verificar headers
            content_type = response.headers.get('content-type', '')
            if 'spreadsheet' in content_type:
                print("✓ Tipo de contenido correcto (Excel)")
            
            # Guardar archivo para verificar
            fecha_actual = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f'test_plantilla_{fecha_actual}.xlsx'
            
            with open(nombre_archivo, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Archivo guardado como: {nombre_archivo}")
            
            # Verificar contenido del Excel
            try:
                excel_file = pd.ExcelFile(nombre_archivo)
                print(f"✓ Hojas encontradas: {excel_file.sheet_names}")
                
                # Verificar hoja de ejemplo
                if 'Ejemplo' in excel_file.sheet_names:
                    df_ejemplo = pd.read_excel(nombre_archivo, sheet_name='Ejemplo')
                    print(f"✓ Hoja 'Ejemplo': {len(df_ejemplo)} filas, {len(df_ejemplo.columns)} columnas")
                    print(f"  Columnas: {list(df_ejemplo.columns)}")
                
                # Verificar hoja plantilla vacía
                if 'Plantilla' in excel_file.sheet_names:
                    df_plantilla = pd.read_excel(nombre_archivo, sheet_name='Plantilla')
                    print(f"✓ Hoja 'Plantilla': {len(df_plantilla)} filas, {len(df_plantilla.columns)} columnas")
                
                # Verificar hoja de instrucciones
                if 'Instrucciones' in excel_file.sheet_names:
                    df_instrucciones = pd.read_excel(nombre_archivo, sheet_name='Instrucciones')
                    print(f"✓ Hoja 'Instrucciones': {len(df_instrucciones)} filas, {len(df_instrucciones.columns)} columnas")
                
                print("\n✅ Prueba de descarga de plantilla completada exitosamente")
                
            except Exception as e:
                print(f"✗ Error leyendo Excel: {e}")
        
        else:
            print(f"✗ Error en la respuesta: {response.status_code}")
            print(f"  Contenido: {response.text[:200]}...")
    
    except Exception as e:
        print(f"✗ Error en la prueba: {e}")

if __name__ == "__main__":
    test_plantilla_download()
