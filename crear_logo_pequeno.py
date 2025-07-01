from PIL import Image, ImageDraw, ImageFont
import os

def create_small_dotarap_logo():
    # Dimensiones más pequeñas
    width, height = 200, 50
    
    # Crear imagen con fondo transparente
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Colores
    red_color = '#f44336'
    yellow_color = '#ffc107'
    white_color = '#ffffff'
    
    # Fondo del logo con bordes redondeados más pequeño
    def draw_rounded_rectangle(draw, bounds, radius, fill):
        x1, y1, x2, y2 = bounds
        draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
        draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
        draw.pieslice([x1, y1, x1 + 2 * radius, y1 + 2 * radius], 180, 270, fill=fill)
        draw.pieslice([x2 - 2 * radius, y1, x2, y1 + 2 * radius], 270, 360, fill=fill)
        draw.pieslice([x1, y2 - 2 * radius, x1 + 2 * radius, y2], 90, 180, fill=fill)
        draw.pieslice([x2 - 2 * radius, y2 - 2 * radius, x2, y2], 0, 90, fill=fill)
    
    # Fondo rojo redondeado más pequeño
    draw_rounded_rectangle(draw, (2, 2, width-2, height-2), 8, red_color)
    
    # Iconos de personas más pequeños
    # Persona 1
    draw.ellipse([12, 12, 22, 22], fill=white_color)  # Cabeza
    draw.ellipse([10, 22, 24, 32], fill=white_color)  # Cuerpo
    
    # Persona 2 (más pequeña)
    draw.ellipse([26, 15, 33, 22], fill=white_color)  # Cabeza
    draw.ellipse([24, 22, 35, 30], fill=white_color)  # Cuerpo
    
    try:
        # Intentar usar fuente del sistema más pequeña
        font_large = ImageFont.truetype("arial.ttf", 20)
        font_ap = ImageFont.truetype("arial.ttf", 24)
    except:
        # Usar fuente por defecto si no encuentra Arial
        font_large = ImageFont.load_default()
        font_ap = ImageFont.load_default()
    
    # Texto "Dotar" más pequeño
    draw.text((45, 15), "Dotar", fill=white_color, font=font_large)
    
    # Texto "AP" en amarillo más pequeño
    draw.text((105, 12), "AP", fill=yellow_color, font=font_ap)
    
    # Punto decorativo más pequeño
    draw.ellipse([135, 20, 140, 25], fill=yellow_color)
    
    # Guardar el logo
    logo_path = 'app/static/img/dotarap-logo.png'
    img.save(logo_path, 'PNG')
    
    print(f"✅ Logo PNG pequeño creado: {logo_path}")
    print(f"📐 Dimensiones: {width}x{height} píxeles")
    print(f"🎨 Colores: Rojo {red_color}, Amarillo {yellow_color}")
    print(f"📁 Tamaño: {os.path.getsize(logo_path)} bytes")

if __name__ == "__main__":
    create_small_dotarap_logo()
