import tkinter as tk
from Voiture import Voiture
from feuTricolore import FeuCirculation

class Carrefour:
    def __init__(self, canvas):
        self.canvas = canvas
        self.feux = {}
        self.voitures = []

        # Dessiner la route en croix
        self.canvas.create_rectangle(200, 0, 400, 600, fill="gray")  # vertical
        self.canvas.create_rectangle(0, 200, 600, 400, fill="gray")  # horizontal
        # Ligne centrale pointillée
        #Verticale
        for y in range(0, 200, 40):
            canvas.create_rectangle(300, y, 310, y + 20, fill="white")
        #horizontale
        for x in range(600, 400, -40):
            canvas.create_rectangle(x, 300, x-20, 310, fill="white")

        # Créer les 4 feux tricolores
        self.feux["haut"] = FeuCirculation(canvas, 90, 20)
        self.feux["droite"] = FeuCirculation(canvas, 410, 20)

        # Créer les voitures (une par direction)
        self.voitures.append(Voiture(canvas, 245, 0, couleur="red", direction="bas"))     # descend
        self.voitures.append(Voiture(canvas, 550, 230, couleur="yellow", direction="gauche"))# va à gauche

        # Démarrer l’animation
        self.animer()

    def feu_est_vert(self, direction):
        """Retourne True si le feu correspondant est vert"""
        return self.feux[direction].etat == "green"

    def animer(self):
        for voiture in self.voitures:
            dir = voiture.direction
            x1, y1, x2, y2 = self.canvas.coords(voiture.carrosserie)

            # Détection de la zone d’arrêt avant le carrefour
            if dir == "bas" and y2 < 200:
                if self.feu_est_vert("haut"):
                    voiture.bouger()
            elif dir == "haut" and y1 > 400:
                if self.feu_est_vert("bas"):
                    voiture.bouger()
            elif dir == "droite" and x2 < 200:
                if self.feu_est_vert("gauche"):
                    voiture.bouger()
            elif dir == "gauche" and x1 > 400:
                if self.feu_est_vert("droite"):
                    voiture.bouger()
            else:
                voiture.bouger()  # continue après le carrefour

        self.canvas.after(50, self.animer)
