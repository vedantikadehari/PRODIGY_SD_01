import tkinter as tk
from tkinter import messagebox

def convert_temperature(event=None):
    try:
        T = float(entry_temp.get())
        Unit = entry_unit.get().upper()
        if Unit == "C":
            F = (T * 9/5) + 32
            K = T + 273.15
            result = f"Fahrenheit = {round(F,2)} F\nKelvin = {round(K,2)} K"
        elif Unit == "F":
            C = (T - 32) * 5/9
            K = C + 273.15
            result = f"Celsius = {round(C,2)} C\nKelvin = {round(K,2)} K"
        elif Unit == "K":
            C = T - 273.15
            F = (C * 9/5) + 32
            result = f"Celsius = {round(C,2)} C\nFahrenheit = {round(F,2)} F"
        else:
            messagebox.showerror("Error", "Invalid input! Enter C, F, or K.")
            return
        lbl_result.config(text=result)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for temperature.")

root = tk.Tk()
root.title("Temperature Converter")

tk.Label(root, text="Enter Temperature:").pack()
entry_temp = tk.Entry(root)
entry_temp.pack()

tk.Label(root, text="Enter Unit (C/K/F):").pack()
entry_unit = tk.Entry(root)
entry_unit.pack()

tk.Button(root, text="Convert", command=convert_temperature).pack(pady=5)
lbl_result = tk.Label(root, text="", fg="blue")
lbl_result.pack()

root.bind('<Return>', convert_temperature)
root.mainloop()