class Voiture:
    def __init__(self, canvas, x, y, couleur="red", direction="bas"):
        self.canvas = canvas
        self.couleur = couleur
        self.direction = direction
        self.vitesse = 5

        # Dessiner la carrosserie
        self.carrosserie = canvas.create_rectangle(x, y, x + 40, y + 50, fill=couleur, outline="black")

        # Dessiner les roues
        self.roues = [
            canvas.create_oval(x-10, y+5, x, y + 15, fill="black"),#sup gauche
            canvas.create_oval(x + 40, y+5, x + 50, y + 15, fill="black"),#sup droite
            canvas.create_oval(x-10, y + 35, x , y + 45, fill="black"),#inf gauche
            canvas.create_oval(x + 40, y+35, x + 50, y + 45, fill="black")#inf droite
        ]

    def bouger(self):
        dx, dy = 0, 0
        if self.direction == "bas":
            dy = self.vitesse
        elif self.direction == "haut":
            dy = -self.vitesse
        elif self.direction == "droite":
            dx = self.vitesse
        elif self.direction == "gauche":
            dx = -self.vitesse

        self.canvas.move(self.carrosserie, dx, dy)
        for roue in self.roues:
            self.canvas.move(roue, dx, dy)
