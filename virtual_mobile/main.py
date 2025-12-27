import tkinter as tk
from boot import BootScreen
from home import HomeScreen

class VirtualPhone(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Virtual Mobile Phone")
        self.geometry("360x640")
        self.resizable(False, False)
        self.configure(bg="black")

        self.boot = BootScreen(self, self.start_home)

    def start_home(self):
        self.boot.destroy()
        HomeScreen(self)

if __name__ == "__main__":
    app = VirtualPhone()
    app.mainloop()
