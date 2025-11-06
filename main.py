import tkinter as tk
from Circ import Carrefour

fenetre = tk.Tk()
fenetre.geometry("600x500")
canvas = tk.Canvas(fenetre, width=600, height=500, bg="green")
canvas.pack()

carr=Carrefour(canvas)

fenetre.mainloop()
