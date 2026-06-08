import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk
df = pd.read_csv('dataset.csv')
numeric_columns = [
    "Unnamed: 0",
    "Average Rating",
    "Number of Reviews",
]
root = tk.Tk()
root.title("Scatter Plot")
tk.Label(root, text="Ось X").pack()
x_var = tk.StringVar()
x_combo = ttk.Combobox(root, textvariable=x_var)
x_combo['values'] = numeric_columns
x_combo.current(0)
x_combo.pack()
tk.Label(root, text="Ось Y").pack()
y_var = tk.StringVar()
y_combo = ttk.Combobox(root, textvariable=y_var)
y_combo['values'] = numeric_columns
y_combo.current(1)
y_combo.pack()
def build_plot():
    x = x_var.get()
    y = y_var.get()
    plt.figure(figsize=(8, 6))
    plt.scatter(
        df[x],
        df[y],
        marker='o',
    )
    plt.xlabel(x)
    plt.ylabel(y)
    plt.title("Scatter Plot")
    plt.grid(True)
    plt.show()

button = tk.Button(
    root,
    text="Построить график",
    command=build_plot
)
button.pack(pady=10)
root.mainloop()