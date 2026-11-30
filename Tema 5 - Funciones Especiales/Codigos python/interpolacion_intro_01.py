import matplotlib.pyplot as plt
import numpy as np
import os
from scipy.interpolate import make_interp_spline

carpeta_actual = os.path.dirname(os.path.abspath(__file__))

print(carpeta_actual)

# 1. Definir los datos experimentales (coordenadas aproximadas a la imagen)
x_datos = np.array([0.6, 4.3, 6.5, 8.1])
y_datos = np.array([0.8, 4.3, 5.7, 8.2])

# 2. Calcular la curva de interpolación suave (Spline cúbico)
x_suave = np.linspace(0, 8.5, 300)
spline = make_interp_spline(x_datos, y_datos, k=3)
y_interp = spline(x_suave)

# 3. Calcular la recta de ajuste lineal (mínimos cuadrados)
pendiente, intercepto = np.polyfit(x_datos, y_datos, 1)
y_ajuste = pendiente * x_suave + intercepto

# 4. Configurar la figura y los ejes
fig, ax = plt.subplots(figsize=(8, 5), dpi=100)

# Graficar la curva de interpolación (línea sólida gruesa)
ax.plot(x_suave, y_interp, color="#1a1a1a", linewidth=2.5, zorder=2)

# Graficar la recta de ajuste lineal (línea discontinua)
ax.plot(
    x_suave,
    y_ajuste,
    color="#333333",
    linestyle=(0, (12, 6)),
    linewidth=1.2,
    zorder=1,
)

# Graficar los puntos experimentales (círculos blancos con borde oscuro)
ax.scatter(
    x_datos,
    y_datos,
    facecolors="white",
    edgecolors="#333333",
    s=90,
    linewidth=1.3,
    zorder=3,
)

# 5. Agregar textos y flechas (anotaciones)
estilo_flecha = dict(
    arrowstyle="-|>", color="#1a1a1a", lw=1.2, mutation_scale=14
)
color_texto = "#111144"

ax.annotate(
    "Ajuste lineal",
    xy=(6.2, pendiente * 6.2 + intercepto),
    xytext=(2.7, 7.6),
    fontsize=15,
    color=color_texto,
    arrowprops=estilo_flecha,
)

ax.annotate(
    "Curva de interpolación",
    xy=(5.2, spline(5.2)),
    xytext=(1.7, 5.6),
    fontsize=15,
    color=color_texto,
    arrowprops=estilo_flecha,
)

ax.annotate(
    "Datos experimentales",
    xy=(4.35, 4.2),
    xytext=(4.9, 2.0),
    fontsize=15,
    color=color_texto,
    arrowprops=estilo_flecha,
)

# 6. Dar formato minimalista a los ejes (estilo diagrama de libro)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_linewidth(1.2)
ax.spines["bottom"].set_linewidth(1.2)
ax.spines["left"].set_color("#333333")
ax.spines["bottom"].set_color("#333333")

# Ocultar números y marcas de graduación
ax.set_xticks([])
ax.set_yticks([])

# Establecer límites de los ejes
ax.set_xlim(0, 8.8)
ax.set_ylim(0, 9.2)

# Etiquetas 'x' e 'y' en los extremos de los ejes
ax.text(8.9, -0.1, "x", fontsize=22, fontstyle="italic", va="center")
ax.text(-0.25, 9.3, "y", fontsize=22, fontstyle="italic", ha="center")

plt.tight_layout()

# 7. Guardar las imágenes (SIEMPRE antes de plt.show())
plt.savefig("grafica_interpolacion_03.png", format="png", dpi=300, bbox_inches="tight")
plt.savefig("grafica_interpolacion_03.eps", format="eps", bbox_inches="tight")

plt.show()
