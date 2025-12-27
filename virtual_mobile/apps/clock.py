import tkinter as tk
import datetime
import pytz

class ClockApp(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Clock")
        self.geometry("320x300")

        self.label = tk.Label(self, font=("Arial", 16))
        self.label.pack(pady=10)

        self.zone = tk.StringVar(value="Asia/Kolkata")

        options = ["Asia/Kolkata", "UTC", "US/Eastern", "Europe/London"]
        tk.OptionMenu(self, self.zone, *options).pack()

        self.update_time()

    def update_time(self):
        tz = pytz.timezone(self.zone.get())
        now = datetime.datetime.now(tz)
        self.label.config(text=now.strftime("%H:%M:%S"))
        self.after(1000, self.update_time)
