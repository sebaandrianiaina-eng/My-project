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
        for y in range(0, 200, 40):  # verticale
            canvas.create_rectangle(300, y, 310, y + 20, fill="white")
        for x in range(600, 400, -40):  # horizontale
            canvas.create_rectangle(x, 300, x - 20, 310, fill="white")

        # Créer les 2 feux tricolores
        self.feux["haut"] = FeuCirculation(canvas, 90, 20)
        self.feux["droite"] = FeuCirculation(canvas, 410, 20)

        # Créer les voitures
        self.voitures.append(Voiture(canvas, 245, 0, couleur="red", direction="bas"))       # descend
        self.voitures.append(Voiture(canvas, 550, 230, couleur="yellow", direction="gauche"))# va à gauche

        # Initialiser le cycle de feux
        self.etat_cycle = "haut"
        self.cycle_feux()

        # Démarrer l’animation des voitures
        self.animer()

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

    def animer(self):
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
                voiture.bouger()  # continue après le carrefour

        self.canvas.after(50, self.animer)
