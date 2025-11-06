import tkinter as tk

class FeuCirculation:
    def __init__(self, canvas, x, y):
        self.canvas = canvas
        self.x = x
        self.y = y
        self.mode_auto = True  # True = automatique, False = manuel
        self.etat = "red"      # État initial
        self.duree = {"red": 7000, "green": 7000, "orange": 2000}  # Durées en ms

        # Dessiner le boîtier du feu
        self.boite = canvas.create_rectangle(x, y, x + 35, y + 135, fill="black")
        self.trepied = canvas.create_rectangle(x + 15, y + 135, x + 20, y + 180, fill="black")

        # Dessiner les trois feux
        self.feux = {
            "red": canvas.create_oval(x + 5, y + 10, x + 30, y + 35, fill="red"),
            "orange": canvas.create_oval(x + 5, y + 55, x + 30, y + 80, fill="gray"),
            "green": canvas.create_oval(x + 5, y + 100, x + 30, y + 125, fill="gray")
        }

        # Créer un cadre pour les boutons
        self.cadre_boutons = tk.Frame(canvas.master, bg="lightgray", bd=2, relief="ridge")
        self.cadre_boutons.place(x=x + 45, y=y)

        # Boutons stylés
        self.boutons = {
            "rouge": tk.Button(self.cadre_boutons, text="Rouge", width=10, height=2,
                               bg="red", fg="white", font=("Arial", 10, "bold"),
                               activebackground="darkred", command=lambda: self.set_etat("red")),
            "orange": tk.Button(self.cadre_boutons, text="Orange", width=10, height=2,
                                bg="orange", fg="black", font=("Arial", 10, "bold"),
                                activebackground="darkorange", command=lambda: self.set_etat("orange")),
            "vert": tk.Button(self.cadre_boutons, text="Vert", width=10, height=2,
                              bg="green", fg="white", font=("Arial", 10, "bold"),
                              activebackground="darkgreen", command=lambda: self.set_etat("green")),
            "mode": tk.Button(self.cadre_boutons, text="Mode Auto", width=10, height=2,
                              bg="gray", fg="white", font=("Arial", 10, "bold"),
                              activebackground="dimgray", command=self.toggle_mode)
        }

        # Positionner les boutons dans le cadre
        self.boutons["rouge"].pack(pady=2)
        self.boutons["orange"].pack(pady=2)
        self.boutons["vert"].pack(pady=2)
        self.boutons["mode"].pack(pady=2)

        # Démarrer le cycle automatique
        self.canvas.after(self.duree[self.etat], self.changer_etat_auto)

    def set_etat(self, couleur):
        self.etat = couleur
        for c in self.feux:
            self.canvas.itemconfig(self.feux[c], fill="gray")
        self.canvas.itemconfig(self.feux[couleur], fill=couleur)

    def changer_etat_auto(self):
        if not self.mode_auto:
            return  # Ne rien faire si en mode manuel

        # Cycle standard : rouge → vert → orange → rouge
        suivant = {"red": "green", "green": "orange", "orange": "red"}
        self.set_etat(suivant[self.etat])
        self.canvas.after(self.duree[self.etat], self.changer_etat_auto)

    def toggle_mode(self):
        self.mode_auto = not self.mode_auto
        if self.mode_auto:
            self.changer_etat_auto()
