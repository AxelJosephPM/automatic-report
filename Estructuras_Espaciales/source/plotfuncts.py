#////////////
# ELIMINAR
#////////////

import matplotlib.pyplot as plt
import numpy as np



# Coordenadas de los nodos
nodes = {
    1: (0, 1),
    2: (1, 0.75),
    3: (0, 0),
    4: (1, 0.25)
}

# Elementos de la cercha (conectando nodos)
elements = [
    (1, 2), (1, 3), (3, 4), (2, 4), (2, 3)
]

# Dibujar estructura
fig, ax = plt.subplots(figsize=(6,6))
for elem in elements:
    n1, n2 = elem
    x_values = [nodes[n1][0], nodes[n2][0]]
    y_values = [nodes[n1][1], nodes[n2][1]]
    ax.plot(x_values, y_values, 'k-', linewidth=1.5)

# Dibujar nodos
for node, (x, y) in nodes.items():
    ax.scatter(x, y, color='red', s=100, zorder=3)
    ax.text(x, y + 0.05, str(node), fontsize=12, ha='center')

# Dibujar restricciones (apoyos)
ax.plot(0, 1, 'ks', markersize=10)  # Apoyo fijo
ax.plot(0, 0, 'ko', markersize=10)  # Apoyo móvil

# Dibujar fuerza en el nodo 4
force_x, force_y = nodes[4]
ax.arrow(force_x, force_y - 0.05, 0, -0.1, head_width=0.05, head_length=0.05, fc='green', ec='green')
ax.text(force_x + 0.05, force_y - 0.15, 'F', fontsize=12, color='green')

# Ajustes del gráfico
ax.set_xlim(-0.2, 1.2)
ax.set_ylim(-0.2, 1.2)
ax.set_xticks([])
ax.set_yticks([])
ax.set_aspect('equal')
ax.set_title("Estructura de cercha")
plt.show()


plt.savefig("grafica.png")