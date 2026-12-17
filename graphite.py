
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Création de la figure
fig, ax = plt.subplots(figsize=(8, 5))

# Définition de la couleur du fond
fig.patch.set_facecolor("#E2D9C8")

# Représentation de la surface du papier
ax.fill_between([0, 10], 0, 2, color="#F7F4ED")

# Fixer la génération aléatoire pour obtenir
# la même illustration à chaque exécution
np.random.seed(42)

# Dessiner les fibres du papier
for i in range(60):
    # Générer les coordonnées aléatoires de chaque fibre
    x = np.random.uniform(0, 9)
    y = np.random.uniform(0.2, 1.8)

    # Représenter chaque fibre par un segment
    ax.plot([x, x+0.8], [y, y+0.1],
            color="#B6A68E", linewidth=2)

# Dessiner le corps du crayon
ax.fill([5, 6, 8, 7], [3, 2.5, 6.5, 7],
        color="#DBAC53")

# Dessiner la partie en bois de la pointe
ax.fill([5, 6, 4.8], [3, 2.5, 2],
        color="#F2D3A5")

# Dessiner la mine de graphite
ax.fill([4.88, 5.2, 4.8], [2.4, 2.2, 2],
        color="#363B39")

# Générer les positions des 70 particules de graphite
x = np.random.uniform(4.8, 9.5, 70)
y = np.random.uniform(1.8, 2.1, 70)

# Représenter les particules par des points noirs
ax.scatter(x, y, color="#363B39", s=12)

# Indiquer le frottement au point de contact
# entre le crayon et le papier
ax.annotate("Friction", xy=(4.8, 2), xytext=(1, 3.5),
            arrowprops=dict(arrowstyle="->"),
            fontsize=14)

# Indiquer les particules de graphite déposées
# sur la surface du papier
ax.annotate("Graphite particles",
            xy=(8, 2), xytext=(7, 3.5),
            arrowprops=dict(arrowstyle="->"),
            fontsize=12)

# Ajouter le texte désignant les fibres du papier
ax.text(5, 0.6, "Paper fibres",
        ha="center", fontsize=14)

# Définir les limites de la figure
ax.set_xlim(0, 11)
ax.set_ylim(-0.2, 7.5)

# Conserver les mêmes proportions sur les deux axes
ax.set_aspect("equal")

# Masquer les axes et les graduations
ax.axis("off")

# Enregistrer l'illustration sur le bureau
# au format PNG avec une résolution de 300 dpi
plt.savefig(
    r"C:\Users\ibehl\Desktop\graphite.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="#E2D9C8"
)

# Fermer la figure
plt.close()

# Afficher un message de confirmation
print("Image enregistree sur le bureau !")
