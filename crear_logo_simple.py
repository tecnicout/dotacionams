from PIL import Image, ImageDraw, ImageFont
import os

def create_dotarap_logo():
    # Dimensiones del logo
    width, height = 300, 80
    
    # Crear imagen con fondo transparente
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Colores
    red_color = '#f44336'
    yellow_color = '#ffc107'
    white_color = '#ffffff'
    
    # Fondo del logo con bordes redondeados
    def draw_rounded_rectangle(draw, bounds, radius, fill):
        x1, y1, x2, y2 = bounds
        draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
        draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
        draw.pieslice([x1, y1, x1 + 2 * radius, y1 + 2 * radius], 180, 270, fill=fill)
        draw.pieslice([x2 - 2 * radius, y1, x2, y1 + 2 * radius], 270, 360, fill=fill)
        draw.pieslice([x1, y2 - 2 * radius, x1 + 2 * radius, y2], 90, 180, fill=fill)
        draw.pieslice([x2 - 2 * radius, y2 - 2 * radius, x2, y2], 0, 90, fill=fill)
    
    # Fondo rojo redondeado
    draw_rounded_rectangle(draw, (5, 5, width-5, height-5), 15, red_color)
    
    # Agregar iconos de personas simples
    # Persona 1
    draw.ellipse([20, 20, 35, 35], fill=white_color)  # Cabeza
    draw.ellipse([15, 35, 40, 55], fill=white_color)  # Cuerpo
    
    # Persona 2 (más pequeña)
    draw.ellipse([45, 25, 55, 35], fill=white_color)  # Cabeza
    draw.ellipse([42, 35, 58, 50], fill=white_color)  # Cuerpo
    
    try:
        # Intentar usar fuente del sistema
        font_large = ImageFont.truetype("arial.ttf", 36)
        font_ap = ImageFont.truetype("arial.ttf", 42)
    except:
        # Usar fuente por defecto si no encuentra Arial
        font_large = ImageFont.load_default()
        font_ap = ImageFont.load_default()
    
    # Texto "Dotar"
    draw.text((80, 25), "Dotar", fill=white_color, font=font_large)
    
    # Texto "AP" en amarillo
    draw.text((180, 20), "AP", fill=yellow_color, font=font_ap)
    
    # Punto decorativo
    draw.ellipse([240, 35, 250, 45], fill=yellow_color)
    
    # Guardar el logo
    logo_path = 'app/static/img/dotarap-logo.png'
    img.save(logo_path, 'PNG')
    
    print(f"✅ Logo PNG creado exitosamente: {logo_path}")
    print(f"📐 Dimensiones: {width}x{height} píxeles")
    print(f"🎨 Colores: Rojo {red_color}, Amarillo {yellow_color}")
    print(f"📁 Tamaño: {os.path.getsize(logo_path)} bytes")

if __name__ == "__main__":
    create_dotarap_logo()
