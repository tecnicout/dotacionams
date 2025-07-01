import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

# Configurar figura
fig, ax = plt.subplots(1, 1, figsize=(8, 2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 2)
ax.axis('off')

# Colores corporativos
red_primary = '#f44336'
red_dark = '#d32f2f' 
yellow_accent = '#ffc107'
yellow_dark = '#ff9800'
white = '#ffffff'

# Fondo con gradiente simulado
for i in range(100):
    alpha = 0.3 + (i/100) * 0.7
    color = plt.cm.Reds(alpha)
    rect = patches.Rectangle((0, 0), 10, 2, 
                           facecolor=color, alpha=0.1)
    ax.add_patch(rect)

# Fondo principal del logo
logo_bg = FancyBboxPatch((0.2, 0.3), 7, 1.4, 
                        boxstyle="round,pad=0.1",
                        facecolor=red_primary,
                        edgecolor=red_dark,
                        linewidth=2)
ax.add_patch(logo_bg)

# Iconos de personas (representando dotación)
# Persona 1
circle1 = patches.Circle((1.2, 1.3), 0.15, facecolor=white, alpha=0.9)
ax.add_patch(circle1)
person1 = patches.Ellipse((1.2, 0.9), 0.3, 0.4, facecolor=white, alpha=0.9)
ax.add_patch(person1)

# Persona 2 (más pequeña, en segundo plano)
circle2 = patches.Circle((1.7, 1.2), 0.12, facecolor=white, alpha=0.7)
ax.add_patch(circle2)
person2 = patches.Ellipse((1.7, 0.85), 0.25, 0.35, facecolor=white, alpha=0.7)
ax.add_patch(person2)

# Texto "Dotar"
ax.text(2.5, 1, 'Dotar', fontsize=32, fontweight='bold', 
        color=white, fontfamily='sans-serif',
        verticalalignment='center')

# Texto "AP" con color amarillo
ax.text(4.8, 1, 'AP', fontsize=36, fontweight='900', 
        color=yellow_accent, fontfamily='sans-serif',
        verticalalignment='center')

# Punto de acento
circle_accent = patches.Circle((6.2, 1), 0.08, facecolor=yellow_accent)
ax.add_patch(circle_accent)

# Subtítulo
ax.text(5, 0.2, 'Control y dotación con identidad AP', 
        fontsize=10, fontweight='normal', 
        color='#666666', fontfamily='sans-serif',
        horizontalalignment='center')

# Elementos decorativos
# Líneas de diseño
for i in range(3):
    y_pos = 1.6 - i*0.1
    line = patches.Rectangle((7.5, y_pos), 1.8, 0.02, 
                           facecolor=yellow_accent, alpha=0.6-i*0.2)
    ax.add_patch(line)

plt.tight_layout()
plt.savefig('e:/000000000001/ANALISIS DOTACION/app/static/img/dotarap-logo.png', 
            dpi=300, bbox_inches='tight', facecolor='none', 
            edgecolor='none', transparent=True)
plt.close()

print("✅ Logo PNG creado: app/static/img/dotarap-logo.png")
print("📐 Resolución: 300 DPI, fondo transparente")
print("🎨 Colores: Rojo corporativo #f44336, amarillo #ffc107")
print("👥 Elementos: Iconos de personas, texto DotarAP, líneas decorativas")
