import tkinter as tk
from tkinter import ttk

class BootScreen(tk.Frame):
    def __init__(self, parent, callback):
        super().__init__(parent, bg="black")
        self.pack(fill="both", expand=True)

        self.label = tk.Label(
            self,
            text="VMobile",
            fg="white",
            bg="black",
            font=("Arial", 40, "bold")
        )
        self.label.pack(expand=True)

        self.progress = ttk.Progressbar(self, length=250, mode="determinate")
        self.progress.pack(pady=20)

        self.callback = callback
        self.load()

    def load(self):
        for i in range(101):
            self.after(i * 25, lambda v=i: self.progress.configure(value=v))

        self.after(2800, self.callback)
