
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle

# Création de la figure
fig, ax = plt.subplots(figsize=(8, 4))
fig.patch.set_facecolor("#E2D9C8")

# Positions des particules de graphite
np.random.seed(42)
x = np.random.uniform(2, 8, 100)
y = np.random.uniform(1.8, 2.1, 100)

# Positions des fibres du papier
fx = np.random.uniform(0, 9, 60)
fy = np.random.uniform(0.2, 1.7, 60)

# Fonction appelée pour chaque image de l'animation
def animate(frame):

    ax.clear()

    # Dessiner le papier
    ax.fill_between([0, 10], 0, 2, color="#F7F4ED")

    # Dessiner les fibres du papier
    for i in range(60):
        ax.plot([fx[i], fx[i]+0.8],
                [fy[i], fy[i]+0.1],
                color="#B6A68E", linewidth=2)

    # Déplacement horizontal de la gomme
    position = 0.5 + min(frame, 70)*0.11

    # Particules qui restent sur le papier
    remaining = x > position + 1.6

    ax.scatter(x[remaining], y[remaining],
               color="#363B39", s=12)

    # Dessiner la gomme
    gomme = Rectangle(
        (position, 2), 1.6, 1.1,
        facecolor="#648577",
        edgecolor="#263D36"
    )

    ax.add_patch(gomme)

    # Particules de graphite collées à la gomme
    if frame > 5:
        ax.scatter(
            position + np.linspace(0.1, 1.5, 10),
            [2.05]*10,
            color="#363B39", s=12
        )

    # Résidus de gomme laissés derrière elle
    for i in range(2, int(position)):
        ax.plot(i, 2.15, marker="o",
                color="#648577", markersize=7)

        ax.plot(i, 2.15, marker="o",
                color="#363B39", markersize=3)

    # Afficher les phénomènes progressivement
    if frame < 20:
        titre = "1. Friction"
    elif frame < 40:
        titre = "2. Adhesion"
    elif frame < 71:
        titre = "3. Abrasion"
    else:
        titre = "Graphite removed!"

    ax.text(5, 4.3, titre,
            ha="center", fontsize=18,
            color="#263D36", fontweight="bold")

    # Légende du papier
    ax.text(5, 0.5, "Paper fibres",
            ha="center", fontsize=13)

    # Dimensions de la figure
    ax.set_xlim(0, 10.5)
    ax.set_ylim(-0.2, 5)
    ax.set_aspect("equal")
    ax.axis("off")

# Création de l'animation
animation = FuncAnimation(
    fig, animate, frames=90, interval=100
)

# Enregistrement du GIF sur le bureau
animation.save(
    r"C:\Users\ibehl\Desktop\eraser.gif",
    writer=PillowWriter(fps=10),
    dpi=120
)

plt.close()

print("Animation enregistree sur le bureau !")
