import tkinter as tk

class Calculator(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Calculator")
        self.geometry("300x400")

        self.expr = ""
        self.display = tk.Entry(self, font=("Arial", 18))
        self.display.pack(fill="x", padx=10, pady=10)

        buttons = [
            "C", "/", "*", "-",
            "7", "8", "9", "+",
            "4", "5", "6", "=",
            "1", "2", "3", "0",
            "."
        ]

        frame = tk.Frame(self)
        frame.pack()

        for i, b in enumerate(buttons):
            if b == "C":
                cmd = self.clear
            elif b == "=":
                cmd = lambda x=b: self.press(x)
            else:
                cmd = lambda x=b: self.press(x)

            tk.Button(
                frame,
                text=b,
                width=5,
                height=2,
                command=cmd
            ).grid(row=i // 4, column=i % 4, padx=5, pady=5)

    def press(self, val):
        if val == "=":
            try:
                self.expr = str(eval(self.expr))
            except:
                self.expr = "Error"
        else:
            self.expr += val

        self.display.delete(0, tk.END)
        self.display.insert(0, self.expr)
    def clear(self):
        self.expr = ""
        self.display.delete(0, tk.END)
