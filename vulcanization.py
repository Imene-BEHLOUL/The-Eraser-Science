
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Couleurs de la présentation
green = "#648577"
dark_green = "#263D36"
gold = "#DBAC53"
background = "#E2D9C8"

# Création de la figure
fig, ax = plt.subplots(figsize=(10, 4))

# Couleur du fond
fig.patch.set_facecolor(background)
ax.set_facecolor(background)

x = np.linspace(0, 3, 300)

# Chaînes de polymères
def polymer(x, i):
    return 0.18 * np.sin(3*x + i) + i*0.65

# Avant et après la vulcanisation
for i in range(3):
    y = polymer(x, i)

    # Avant
    ax.plot(x, y, color=green, linewidth=4)

    # Après
    ax.plot(x + 5, y, color=green, linewidth=4)

# Création des ponts de soufre
for i, positions in enumerate([[0.5, 1.8], [1.1, 2.5]]):
    for p in positions:
        ax.plot(
            [p + 5, p + 5],
            [polymer(p, i), polymer(p, i+1)],
            color=gold,
            linewidth=4
        )

# Flèche de transformation
ax.annotate(
    "",
    xy=(4.8, 0.65),
    xytext=(3.2, 0.65),
    arrowprops=dict(
        arrowstyle="->",
        color=dark_green,
        lw=2.5
    )
)

ax.text(
    4, 0.9, "Sulfur + Heat",
    ha="center",
    fontsize=12,
    color=dark_green
)

# Titres
ax.text(
    1.5, 1.9, "Natural rubber",
    ha="center",
    fontsize=15,
    fontweight="bold",
    color=dark_green
)

ax.text(
    6.5, 1.9, "Vulcanized rubber",
    ha="center",
    fontsize=15,
    fontweight="bold",
    color=dark_green
)

# Descriptions
ax.text(
    1.5, -0.5, "Uncross-linked chains",
    ha="center",
    fontsize=12,
    color=dark_green
)

ax.text(
    6.5, -0.5, "Cross-linked chains",
    ha="center",
    fontsize=12,
    color=dark_green
)

# Légende
ax.plot(
    [], [], color=green, lw=4,
    label="Polymer chains"
)

ax.plot(
    [], [], color=gold, lw=4,
    label="Sulfur cross-links"
)

ax.legend(
    loc="lower center",
    ncol=2,
    frameon=False,
    fontsize=11,
    labelcolor=dark_green
)

# Dimensions et suppression des axes
ax.set_xlim(-0.3, 8.3)
ax.set_ylim(-1.3, 2.3)
ax.axis("off")

# Exportation de l'image sur le bureau
plt.savefig(
    r"C:\Users\ibehl\Desktop\vulcanization.png",
    dpi=300,
    transparent=False,
    facecolor=background,
    bbox_inches="tight",
    pad_inches=0.25
)

plt.close()

print("Image enregistree sur le bureau !")
