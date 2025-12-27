import tkinter as tk
import os
from tkinter import messagebox

class Notepad(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Notepad")
        self.geometry("300x400")

        text = tk.Text(self, wrap="word")
        text.pack(fill="both", expand=True)
