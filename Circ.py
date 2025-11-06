import tkinter as tk
import random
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
        for y in range(0, 200, 40):  # verticale
            canvas.create_rectangle(300, y, 310, y + 20, fill="white")
        for x in range(600, 400, -40):  # horizontale
            canvas.create_rectangle(x, 300, x - 20, 310, fill="white")

        # Créer les 2 feux tricolores
        self.feux["haut"] = FeuCirculation(canvas, 90, 20)
        self.feux["droite"] = FeuCirculation(canvas, 410, 20)

        # Initialiser le cycle de feux
        self.etat_cycle = "haut"
        self.cycle_feux()

        # Démarrer l’animation des voitures
        self.animer()

        # Démarrer la génération continue de voitures
        self.generer_voiture()

    def feu_est_vert(self, direction):
        """Retourne True si le feu correspondant est vert"""
        return self.feux[direction].etat == "green"

    def cycle_feux(self):
        """Alterne les feux si les deux sont en mode automatique"""
        if not self.feux["haut"].mode_auto or not self.feux["droite"].mode_auto:
            return  # Ne pas lancer le cycle si l’un des feux est en mode manuel

        if self.etat_cycle == "haut":
            self.feux["haut"].set_etat("green")
            self.feux["droite"].set_etat("red")
            self.canvas.after(self.feux["haut"].duree["green"], self.transition_haut)
        else:
            self.feux["haut"].set_etat("red")
            self.feux["droite"].set_etat("green")
            self.canvas.after(self.feux["droite"].duree["green"], self.transition_droite)

    def transition_haut(self):
        if not self.feux["haut"].mode_auto:
            return
        self.feux["haut"].set_etat("orange")
        self.canvas.after(self.feux["haut"].duree["orange"], self.fin_haut)

    def fin_haut(self):
        if not self.feux["haut"].mode_auto:
            return
        self.feux["haut"].set_etat("red")
        self.etat_cycle = "droite"
        self.cycle_feux()

    def transition_droite(self):
        if not self.feux["droite"].mode_auto:
            return
        self.feux["droite"].set_etat("orange")
        self.canvas.after(self.feux["droite"].duree["orange"], self.fin_droite)

    def fin_droite(self):
        if not self.feux["droite"].mode_auto:
            return
        self.feux["droite"].set_etat("red")
        self.etat_cycle = "haut"
        self.cycle_feux()

    def generer_voiture(self):
        """Ajoute une nouvelle voiture à intervalles réguliers"""
        directions = ["bas", "gauche"]
        couleurs = ["red", "blue", "green", "yellow", "orange", "purple"]

        direction = random.choice(directions)
        couleur = random.choice(couleurs)

        if direction == "bas":
            voiture = Voiture(self.canvas, 245, 0, couleur=couleur, direction="bas")
        elif direction == "gauche":
            voiture = Voiture(self.canvas, 550, 230, couleur=couleur, direction="gauche")

        self.voitures.append(voiture)

        # Relancer la génération dans 3 secondes
        self.canvas.after(3000, self.generer_voiture)

    def animer(self):
        nouvelles_voitures = []
        for voiture in self.voitures:
            dir = voiture.direction
            x1, y1, x2, y2 = self.canvas.coords(voiture.carrosserie)

            # Zone d’arrêt avant le carrefour
            if dir == "bas" and y2 < 200:
                if self.feu_est_vert("haut"):
                    voiture.bouger()
            elif dir == "gauche" and x1 > 400:
                if self.feu_est_vert("droite"):
                    voiture.bouger()
            else:
                voiture.bouger()

            # Garder les voitures visibles
            if y1 < 600 and x2 > -50:
                nouvelles_voitures.append(voiture)

        self.voitures = nouvelles_voitures
        self.canvas.after(50, self.animer)
