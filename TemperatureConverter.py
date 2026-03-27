import tkinter as tk
from tkinter import ttk

class MyGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Temperature Converter")
        self.root.geometry("800x600")

        self.style = ttk.Style()
        self.style.theme_use("clam")

        #MAIN FRAME
        self.frame = ttk.Frame(self.root)
        self.frame.columnconfigure(0, weight=1)
        self.frame.pack(fill='x', pady=200, padx=20)
    

        # BUTTON SECTION #
        self.style.configure("Temp_button.TButton", font=("Comic Sans MS", 20))
        self.style.configure("Selected_temp_button.TButton", font=("Comic Sans MS", 20), background='lightblue')

        self.button_frame = ttk.Frame(self.frame)
        self.button_frame.columnconfigure(0, weight=1)
        self.button_frame.columnconfigure(1, weight=1)
        self.button_frame.columnconfigure(2, weight=1)
        self.button_frame.grid(row=0, column=0)

        self.unit = tk.StringVar()
        self.unit.set("")
        self.buttons = {}

        for i, unit in enumerate(["F", "C", "K"]):
            btn = ttk.Button(self.button_frame, text=unit, command=lambda u=unit: self.select_unit(u))
            btn.grid(row=0, column=i, sticky='we')
            self.buttons[unit] = btn

        self.update_buttons()

        #keybinds
        self.root.bind('<f>', lambda event: self.select_key("F", event))
        self.root.bind('<c>', lambda event: self.select_key("C", event))
        self.root.bind('<k>', lambda event:  self.select_key("K", event))

        # ENTRY SECTION #
        self.input_text = tk.StringVar()
        self.style.configure("input.TEntry", font=("Comic Sans MS", 20), padding=15)
        vcmd = (self.root.register(self.validate_input), "%P")

        self.input = ttk.Entry(self.frame, style="input.TEntry", textvariable=self.input_text, validate="key", validatecommand=vcmd)
        self.input.grid(row=1, column=0)

        self.input.bind("<KeyRelease>", self.convert)

        # OUTPUT SECTION #
        self.style.configure("output.TLabel", font=("Comic Sans MS", 20), padding=10)
        self.output = ttk.Label(self.frame, style="output.TLabel", text="Result", anchor="center")
        self.output.grid(row=2, column=0, sticky='we')


        self.root.mainloop()

    def select_unit(self, u):
        self.unit.set(u)
        self.update_buttons()
        self.convert()

    def update_buttons(self):
        for u, btn in self.buttons.items():
            if self.unit.get() == u:
                btn.config(style="Selected_temp_button.TButton")
            else:
                btn.configure(style="Temp_button.TButton")

    def clean_input(self):
        text = self.input_text.get().strip()

        if text == "":
            return None
        
        try:
            value = float(text)
            return value
        except ValueError:
            self.output.config(text="Please enter a number")
            return None
        
    def validate_input(self, new_value):
        if new_value == "":
            return True
        if new_value in {"-", ".", "-."}:
            return True
        
        try:
            float(new_value)
            return True
        except ValueError:
            return False

    def convert(self, event=None):
        value = self.clean_input()
        if self.unit.get() == "":
            self.output.config(text="Select a unit")
            return
        if value is None:
            return
        elif self.unit.get() == "F":
            self.output.config(text=f"Celsius: {self.F_to_C(value):.2f} || Kelvin: {self.F_to_K(value):.2f}")
        elif self.unit.get() == "C":
            self.output.config(text=f"Fahrenheit: {self.C_to_F(value):.2f} || Kelvin: {self.C_to_K(value):.2f}")
        elif self.unit.get() == "K":
            self.output.config(text=f"Fahrenheit: {self.K_to_F(value):.2f} || Celsius: {self.K_to_C(value):.2f}")

    def F_to_C(self, value):
        return ((value - 32.0) * (5/9))

    def F_to_K(self, value):
        return (self.F_to_C(value) + 273.15)

    def C_to_F(self, value):
        return ((value * 1.8) + 32.0)

    def C_to_K(self, value):
        return (value + 273.15)

    def K_to_C(self, value):
        return (value - 273.15)

    def K_to_F(self, value):
        return (self.C_to_F(self.K_to_C(value)))
    
    def select_key(self, key, event=None):
        self.select_unit(key)
        return "break"

MyGUI()