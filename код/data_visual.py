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
root.title("Data Visualization")
tk.Label(root, text="Тип графика").pack()
plot_var = tk.StringVar()
plot_combo = ttk.Combobox(root, 
textvariable=plot_var)
plot_combo['values'] = (
    "Scatter",
    "Histogram",
    "Bar",
    "Boxplot"
)
plot_combo.current(0)
plot_combo.pack()
tk.Label(root, text="Ось X").pack()
x_var = tk.StringVar()
x_combo = ttk.Combobox(root, 
textvariable=x_var)
x_combo['values'] = numeric_columns
x_combo.current(0)
x_combo.pack()
tk.Label(root, text="Ось Y").pack()
y_var = tk.StringVar()
y_combo = ttk.Combobox(root,
textvariable=y_var)
y_combo['values'] = numeric_columns
y_combo.current(1)
y_combo.pack()
tk.Label(root, text="Цветовая схема").pack()
cmap_var = tk.StringVar()
cmap_combo = ttk.Combobox(root, 
textvariable=cmap_var)
cmap_combo['values'] = (
    "BuPu",
    "viridis",
    "plasma",
    "coolwarm"
)
cmap_combo.current(0)
cmap_combo.pack()
def build_plot():
    x = x_var.get()
    y = y_var.get()
    plot_type = plot_var.get()
    cmap = cmap_var.get()
    plt.figure(figsize=(8, 6))
    if plot_type == "Scatter":
        plt.scatter(
            df[x], 
            df[y]
            )
    elif plot_type == "Histogram":
        plt.hist(
            df[y],
            bins=20
            )
    elif plot_type == "Bar":
       sample = df.head(20)
       plt.bar(
           sample.index,
              sample[y]
       )
    elif plot_type == "Boxplot":
        plt.boxplot(
            df[y]
            )
    plt.title(plot_type)
    plt.grid(True)
    plt.show()
button = tk.Button(
    root,
    text="Построить",
    command=build_plot
)
button.pack(pady=10)
root.mainloop()
