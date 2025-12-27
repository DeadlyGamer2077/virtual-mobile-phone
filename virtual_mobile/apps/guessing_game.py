import tkinter as tk
import random

class GuessingGame(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Guessing Game")
        self.geometry("300x250")

        self.number = random.randint(1, 100)

        tk.Label(self, text="Guess a number (1–100)").pack(pady=10)

        self.entry = tk.Entry(self)
        self.entry.pack()

        self.result = tk.Label(self, text="")
        self.result.pack(pady=10)

        tk.Button(self, text="Check", command=self.check).pack()

    def check(self):
        try:
            guess = int(self.entry.get())
            if guess < self.number:
                self.result.config(text="Too low")
            elif guess > self.number:
                self.result.config(text="Too high")
            else:
                self.result.config(text="Correct!")
        except:
            self.result.config(text="Invalid input")
