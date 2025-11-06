import tkinter as tk
from Voiture import Voiture
from feuTricolore import FeuCirculation

# Créer la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Animation de deux voitures en contre-sens")
fenetre.geometry("600x400")

# Créer le canvas
canvas = tk.Canvas(fenetre, width=600, height=400, bg="green")  # fond vert pour l'herbe
canvas.pack()




# Dessiner la route
route = canvas.create_rectangle(200, 1, 400, 399, fill="gray")

# Ligne centrale pointillée
for y in range(10, 390, 40):
    canvas.create_rectangle(295, y, 305, y + 20, fill="white")

###################################################################
voitureClasse1 = Voiture(canvas, 210, 20, couleur="red", direction="bas")
voitureClasse2 = Voiture(canvas, 320, 350, couleur="green", direction="haut")
voitureClasse3 = Voiture(canvas, 330, 420, couleur="black", direction="haut")


feu = FeuCirculation(canvas, 50, 50)


# Fonction d'animation
def animer():
    #Faire déplacer la voitureClasse
    voitureClasse1.bouger()
    voitureClasse2.bouger()
    voitureClasse3.bouger()

    # Relancer l'animation
    fenetre.after(30, animer)

# Démarrer l'animation
animer()

# Boucle principale
fenetre.mainloop()
