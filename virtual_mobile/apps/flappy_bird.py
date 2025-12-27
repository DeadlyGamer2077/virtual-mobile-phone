import tkinter as tk
import random

class FlappyBird(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Flappy Bird")
        self.geometry("400x500")

        self.canvas = tk.Canvas(self, bg="skyblue")
        self.canvas.pack(fill="both", expand=True)

        self.bird = self.canvas.create_oval(50, 200, 80, 230, fill="yellow")
        self.velocity = 0

        self.pipe = self.canvas.create_rectangle(300, 0, 340, 200, fill="green")

        self.bind("<space>", self.flap)
        self.game_loop()

    def flap(self, event=None):
        self.velocity = -8

    def game_loop(self):
        self.velocity += 1
        self.canvas.move(self.bird, 0, self.velocity)
        self.canvas.move(self.pipe, -3, 0)

        x1, y1, x2, y2 = self.canvas.coords(self.pipe)
        if x2 < 0:
            height = random.randint(100, 300)
            self.canvas.coords(self.pipe, 400, 0, 440, height)

        self.after(30, self.game_loop)
