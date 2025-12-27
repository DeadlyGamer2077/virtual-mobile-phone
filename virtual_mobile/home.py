import tkinter as tk
from apps.calculator import Calculator
from apps.notepad import Notepad
from apps.guessing_game import GuessingGame
from apps.clock import ClockApp
from apps.flappy_bird import FlappyBird

class HomeScreen(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="#1c1c1c")

        self.pack(fill="both", expand=True)

        title = tk.Label(self, text="Virtual Phone", fg="white",
                         bg="#1c1c1c", font=("Arial", 18))
        title.pack(pady=10)

        grid = tk.Frame(self, bg="#1c1c1c")
        grid.pack()

        apps = [
            ("Calculator", Calculator),
            ("Notepad", Notepad),
            ("Clock", ClockApp),
            ("Guess Game", GuessingGame),
            ("Flappy Bird", FlappyBird),
        ]

        row = col = 0
        for name, app in apps:
            btn = tk.Button(
                grid, text=name, width=12, height=3,
                command=lambda a=app: a(self)
            )
            btn.grid(row=row, column=col, padx=10, pady=10)

            col += 1
            if col == 3:
                col = 0
                row += 1
