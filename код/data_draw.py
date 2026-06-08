import tkinter as tk
from tkinter import colorchooser
root = tk.Tk()
root.title("Data Draw")
canvas = tk.Canvas(root, width=800, height=600, bg="white")
canvas.pack()
current_color = "black"
line_width = 2
history = []
def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color
def start_draw(event):
    canvas.old_x = event.x
    canvas.old_y = event.y
def draw(event):
    x1 = canvas.old_x
    y1 = canvas.old_y
    x2 = event.x
    y2 = event.y
    line = canvas.create_line(
        x1,
        y1,
        x2,
        y2,
        fill=current_color,
        width=line_width
    )
    history.append(line)
    canvas.old_x = x2
    canvas.old_y = y2
def undo(event=None):
    if history:
        last = history.pop()
        canvas.delete(last)
def set_width(value):
    global line_width
    line_width = int(value)
color_btn = tk.Button(
    root,
    text="Выбрать цвет",
    command=choose_color
)
color_btn.pack()
width_scale = tk.Scale(
    root,
    from_=1,
    to=10,
    orient="horizontal",
    label="Толщина линии",
    command=set_width
)
width_scale.set(2)
width_scale.pack()
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
root.bind_all("<Control-z>", undo)
root.bind_all("<Command-z>", undo)
root.bind_all("Command-Key-z", undo)
root.mainloop()
