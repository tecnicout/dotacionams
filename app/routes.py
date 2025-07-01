from flask import render_template, request, jsonify, send_file, flash, redirect, url_for, current_app
from app import db
from app.models import Empleado, Dotacion
import pandas as pd
import io
import os
from datetime import datetime

# Crear el blueprint para las rutas
from flask import Blueprint
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    """Página principal del sistema de dotación"""
    try:
        total_empleados = Empleado.query.count()
        total_dotaciones = Dotacion.query.count()
        return render_template('index.html', 
                             total_empleados=total_empleados,
                             total_dotaciones=total_dotaciones)
    except Exception as e:
        # Si hay error con la BD, mostrar página básica
        return render_template('index.html', 
                             total_empleados=0,
                             total_dotaciones=0)

@bp.route('/empleados', methods=['GET', 'POST'])
def empleados():
    """Lista de empleados y manejo de formulario"""
    if request.method == 'POST':
        try:
            # Procesar formulario de nuevo empleado con todos los campos
            # Información Personal
            tipo_documento = request.form.get('tipo_documento')
            identificacion = request.form.get('identificacion')
            nombres_apellidos = request.form.get('nombres_apellidos')
            genero = request.form.get('genero')
            
            # Información Laboral
            estado_laboral = request.form.get('estado_laboral')
            fecha_ingreso = request.form.get('fecha_ingreso')
            fecha_enganche = request.form.get('fecha_enganche')
            codigo_empleado = request.form.get('codigo_empleado')
            tipo_contrato = request.form.get('tipo_contrato')
            cargo = request.form.get('cargo')
            area_trabajo = request.form.get('area_trabajo')
            sueldo = request.form.get('sueldo')
            
            # Información Organizacional
            centro_costo = request.form.get('centro_costo')
            nombre_unidad = request.form.get('nombre_unidad')
            zona_economica = request.form.get('zona_economica')
            linea_costo = request.form.get('linea_costo')
            
            # Información de Dotación
            dotacion_calzado = request.form.get('dotacion_calzado')
            dotacion_camisa = request.form.get('dotacion_camisa')
            dotacion_gorra = request.form.get('dotacion_gorra')
            dotacion_pantalon = request.form.get('dotacion_pantalon')
            dotacion_proteccion = request.form.get('dotacion_proteccion')
            dotacion_buso = request.form.get('dotacion_buso')
            uniforme_dos_piezas = request.form.get('uniforme_dos_piezas')
            genero_dotacion = request.form.get('genero_dotacion')
            
            # Tallas
            talla_calzado = request.form.get('talla_calzado')
            talla_pantalon = request.form.get('talla_pantalon')
            talla_camisa = request.form.get('talla_camisa')
            talla_buso = request.form.get('talla_buso')
            
            # Observaciones
            observaciones_dotacion = request.form.get('observaciones_dotacion')
            
            # Convertir fechas si se proporcionan
            fecha_ingreso_obj = None
            fecha_enganche_obj = None
            if fecha_ingreso:
                try:
                    fecha_ingreso_obj = datetime.strptime(fecha_ingreso, '%Y-%m-%d').date()
                except:
                    pass
            if fecha_enganche:
                try:
                    fecha_enganche_obj = datetime.strptime(fecha_enganche, '%Y-%m-%d').date()
                except:
                    pass
            
            # Convertir sueldo si se proporciona
            sueldo_float = None
            if sueldo:
                try:
                    sueldo_float = float(sueldo)
                except:
                    pass
            
            # Crear nuevo empleado con todos los campos
            nuevo_empleado = Empleado(
                # Información básica
                nombre=nombres_apellidos,
                identificacion=identificacion,
                tipo_documento=tipo_documento,
                genero=genero,
                
                # Información laboral
                estado_laboral=estado_laboral,
                fecha_ingreso=fecha_ingreso_obj,
                fecha_enganche=fecha_enganche_obj,
                codigo_empleado=codigo_empleado,
                tipo_contrato=tipo_contrato,
                cargo=cargo,
                area_trabajo=area_trabajo,
                sueldo=sueldo_float,
                
                # Información organizacional
                centro_costo=centro_costo,
                nombre_unidad=nombre_unidad,
                zona_economica=zona_economica,
                linea_costo=linea_costo,
                
                # Información de dotación
                dotacion_calzado=dotacion_calzado,
                dotacion_camisa=dotacion_camisa,
                dotacion_gorra=dotacion_gorra,
                dotacion_pantalon=dotacion_pantalon,
                dotacion_proteccion=dotacion_proteccion,
                dotacion_buso=dotacion_buso,
                uniforme_dos_piezas=uniforme_dos_piezas,
                genero_dotacion=genero_dotacion,
                
                # Tallas
                talla_calzado=talla_calzado,
                talla_pantalon=talla_pantalon,
                talla_camisa=talla_camisa,
                talla_buso=talla_buso,
                
                # Observaciones
                observaciones_dotacion=observaciones_dotacion
            )
            
            db.session.add(nuevo_empleado)
            db.session.commit()
            flash('Empleado agregado exitosamente con todos los datos', 'success')
        except Exception as e:
            flash(f'Error al agregar empleado: {str(e)}', 'error')
            db.session.rollback()
        
        return redirect(url_for('empleados'))
    
    # GET request - mostrar lista
    try:
        empleados = Empleado.query.all()
        return render_template('empleados.html', empleados=empleados)
    except Exception as e:
        flash(f'Error al cargar empleados: {str(e)}', 'error')
        return render_template('empleados.html', empleados=[])

@bp.route('/dotaciones')
def dotaciones():
    """Lista de dotaciones"""
    try:
        dotaciones = Dotacion.query.all()
        return render_template('dotaciones.html', dotaciones=dotaciones)
    except Exception as e:
        flash(f'Error al cargar dotaciones: {str(e)}', 'error')
        return render_template('dotaciones.html', dotaciones=[])

@bp.route('/api/empleados')
def api_empleados():
    """API para obtener empleados en formato JSON"""
    try:
        empleados = Empleado.query.all()
        return jsonify([{
            'id': emp.id,
            'nombre': emp.nombre,
            'identificacion': emp.identificacion,
            'centro_costo': emp.centro_costo,
            'nombre_unidad': emp.nombre_unidad,
            'zona_economica': emp.zona_economica
        } for emp in empleados])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/api/dotaciones')
def api_dotaciones():
    """API para obtener dotaciones en formato JSON"""
    try:
        dotaciones = Dotacion.query.all()
        return jsonify([{
            'id': dot.id,
            'empleado_id': dot.empleado_id,
            'dotacion_calzado': dot.dotacion_calzado,
            'dotacion_camisa': dot.dotacion_camisa,
            'dotacion_pantalon': dot.dotacion_pantalon,
            'talla_calzado': dot.talla_calzado,
            'talla_camisa': dot.talla_camisa,
            'talla_pantalon': dot.talla_pantalon
        } for dot in dotaciones])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/descargar_plantilla')
def descargar_plantilla():
    """Descargar plantilla Excel para carga masiva de empleados"""
    try:
        # Crear DataFrame con todas las columnas especificadas y dos filas de ejemplo
        df = pd.DataFrame({
            'TipoDocumento': ['CC', 'CC'],
            'Identificacion': ['12345678', '87654321'],
            'Nombre': ['Juan Carlos', 'María Elena'],
            'Apellido': ['Pérez García', 'González López'],
            'Genero': ['M', 'F'],
            'EstadoLaboral': ['Activo', 'Activo'],
            'FechaIngreso': ['2024-01-15', '2024-02-20'],
            'FechaEnganche': ['2024-01-15', '2024-02-20'],
            'CodigoEmpleado': ['EMP001', 'EMP002'],
            'TipoContrato': ['Indefinido', 'Indefinido'],
            'Cargo': ['Operario', 'Supervisor'],
            'AreaTrabajo': ['Producción', 'Calidad'],
            'Sueldo': [1500000, 2200000],
            'CentroCosto': ['CC001', 'CC002'],
            'NombreUnidad': ['Planta 1', 'Laboratorio'],
            'ZonaEconomica': ['Zona Norte', 'Zona Centro'],
            'LineaCosto': ['Operaciones', 'Control'],
            'CodigoCentroTrabajo': ['CT001', 'CT002'],
            'CentroTrabajo': ['Centro Principal', 'Centro Secundario'],
            'TipoCentroTrabajo': ['Principal', 'Auxiliar'],
            'DotacionCalzado': ['Botas de Seguridad', 'Zapatos de Seguridad'],
            'DotacionCamisa': ['Camisa Polo', 'Camisa Ejecutiva'],
            'DotacionGorra': ['Gorra Estándar', 'Gorra Ejecutiva'],
            'DotacionPantalon': ['Jean Industrial', 'Pantalón Formal'],
            'DotacionProteccion': ['Casco + Gafas', 'Gafas Protección'],
            'UniformeDosPiezas': ['Sí', 'No'],
            'TallaCalzado': ['42', '38'],
            'TallaPantalon': ['L', 'M'],
            'TallaCamisa': ['L', 'M'],
            'GeneroDotacion': ['M', 'F'],
            'FechaUltimaDotacion': ['2024-06-01', '2024-06-15'],
            'EstadoDotacion': ['Entregado', 'Pendiente'],
            'ObservacionesDotacion': ['Dotación completa', 'Falta entrega gorra'],
            'Observaciones': ['Empleado nuevo', 'Cambio de área']
        })
        
        # Crear archivo Excel en memoria
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Empleados', index=False)
            
            # Obtener el workbook y worksheet para formatear
            workbook = writer.book
            worksheet = writer.sheets['Empleados']
            
            # Ajustar ancho de columnas
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        output.seek(0)
        
        return send_file(
            output,
            as_attachment=True,
            download_name=f'plantilla_carga_masiva_{datetime.now().strftime("%Y%m%d_%H%M")}.xlsx',
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
    except Exception as e:
        flash(f'Error al generar plantilla: {str(e)}', 'error')
        return redirect(url_for('index'))

@bp.route('/carga_masiva', methods=['GET', 'POST'])
def carga_masiva():
    """Carga masiva de empleados desde archivo Excel"""
    if request.method == 'POST':
        try:
            # Verificar si se subió un archivo
            if 'archivo' not in request.files:
                flash('No se seleccionó ningún archivo', 'error')
                return redirect(request.url)
            
            archivo = request.files['archivo']
            
            # Verificar que el archivo tenga nombre
            if archivo.filename == '':
                flash('No se seleccionó ningún archivo', 'error')
                return redirect(request.url)
            
            # Verificar que sea un archivo Excel
            if not archivo.filename.lower().endswith(('.xlsx', '.xls')):
                flash('El archivo debe ser un Excel (.xlsx o .xls)', 'error')
                return redirect(request.url)
            
            # Leer el archivo Excel
            df = pd.read_excel(archivo, engine='openpyxl')
            
            # Validar que tenga las columnas requeridas
            columnas_requeridas = [
                'TipoDocumento', 'Identificacion', 'Nombre', 'Apellido', 'Genero',
                'EstadoLaboral', 'FechaIngreso', 'FechaEnganche', 'CodigoEmpleado',
                'TipoContrato', 'Cargo', 'AreaTrabajo', 'Sueldo', 'CentroCosto',
                'NombreUnidad', 'ZonaEconomica', 'LineaCosto', 'CodigoCentroTrabajo',
                'CentroTrabajo', 'TipoCentroTrabajo'
            ]
            
            columnas_faltantes = []
            for col in columnas_requeridas:
                if col not in df.columns:
                    columnas_faltantes.append(col)
            
            if columnas_faltantes:
                flash(f'Faltan las siguientes columnas: {", ".join(columnas_faltantes)}', 'error')
                return redirect(request.url)
            
            # Procesar cada fila del Excel
            empleados_creados = 0
            dotaciones_creadas = 0
            errores = []
            
            for index, fila in df.iterrows():
                try:
                    # Verificar si el empleado ya existe
                    empleado_existente = Empleado.query.filter_by(
                        identificacion=str(fila['Identificacion'])
                    ).first()
                    
                    if empleado_existente:
                        errores.append(f'Fila {index + 2}: Empleado con identificación {fila["Identificacion"]} ya existe')
                        continue
                    
                    # Crear nuevo empleado
                    empleado = Empleado(
                        tipo_documento=str(fila.get('TipoDocumento', '')),
                        identificacion=str(fila['Identificacion']),
                        nombre=str(fila['Nombre']),
                        genero=str(fila.get('Genero', '')),
                        email=str(fila.get('Email', '')),
                        estado_laboral=str(fila.get('EstadoLaboral', '')),
                        fecha_ingreso=pd.to_datetime(fila.get('FechaIngreso'), errors='coerce').date() if pd.notna(fila.get('FechaIngreso')) else None,
                        fecha_enganche=pd.to_datetime(fila.get('FechaEnganche'), errors='coerce').date() if pd.notna(fila.get('FechaEnganche')) else None,
                        sueldo=float(fila.get('Sueldo', 0)) if pd.notna(fila.get('Sueldo')) else None,
                        codigo_empleado=str(fila.get('CodigoEmpleado', '')),
                        codigo_centro_costo=str(fila.get('CentroCosto', '')),
                        centro_costo=str(fila.get('CentroCosto', '')),
                        codigo_unidad=str(fila.get('CodigoCentroTrabajo', '')),
                        nombre_unidad=str(fila.get('NombreUnidad', '')),
                        codigo_zona=str(fila.get('CodigoCentroTrabajo', '')),
                        zona_economica=str(fila.get('ZonaEconomica', '')),
                        linea_costo=str(fila.get('LineaCosto', ''))
                    )
                    
                    db.session.add(empleado)
                    db.session.flush()  # Para obtener el ID del empleado
                    empleados_creados += 1
                    
                    # Crear dotación si hay datos de dotación
                    if any([pd.notna(fila.get('DotacionCalzado')), 
                           pd.notna(fila.get('DotacionCamisa')), 
                           pd.notna(fila.get('DotacionPantalon'))]):
                        
                        dotacion = Dotacion(
                            empleado_id=empleado.id,
                            dotacion_calzado=str(fila.get('DotacionCalzado', '')),
                            dotacion_camisa=str(fila.get('DotacionCamisa', '')),
                            dotacion_gorra=str(fila.get('DotacionGorra', '')),
                            dotacion_pantalon=str(fila.get('DotacionPantalon', '')),
                            dotacion_proteccion=str(fila.get('DotacionProteccion', '')),
                            uniforme_dos_piezas=str(fila.get('UniformeDosPiezas', '')),
                            talla_calzado=str(fila.get('TallaCalzado', '')),
                            talla_pantalon=str(fila.get('TallaPantalon', '')),
                            talla_camisa=str(fila.get('TallaCamisa', '')),
                            genero_dotacion=str(fila.get('GeneroDotacion', ''))
                        )
                        
                        db.session.add(dotacion)
                        dotaciones_creadas += 1
                    
                except Exception as e:
                    errores.append(f'Fila {index + 2}: {str(e)}')
                    continue
            
            # Confirmar cambios
            db.session.commit()
            
            # Mostrar resultados
            mensaje = f'Carga completada: {empleados_creados} empleados creados'
            if dotaciones_creadas > 0:
                mensaje += f', {dotaciones_creadas} dotaciones creadas'
            
            if errores:
                mensaje += f'. {len(errores)} errores encontrados'
                flash(mensaje, 'warning')
                for error in errores[:5]:  # Mostrar solo los primeros 5 errores
                    flash(error, 'error')
                if len(errores) > 5:
                    flash(f'... y {len(errores) - 5} errores más', 'error')
            else:
                flash(mensaje, 'success')
            
            return redirect(url_for('empleados'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error al procesar el archivo: {str(e)}', 'error')
            return redirect(request.url)
    
    # GET request - mostrar formulario
    return render_template('carga_masiva.html')

@bp.route('/health')
def health():
    """Endpoint de salud del servidor"""
    return jsonify({
        'status': 'OK',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })


