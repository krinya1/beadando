import tkinter as tk
from tkinter import Canvas, Button, Scale
from jk_modul import JKPaintTool, jk_clear_canvas
from utils import random_brush_size

def run_app():
    root = tk.Tk()
    root.title("Mini Paint — JK")

    canvas = Canvas(root, width=800, height=500, bg="white")
    canvas.pack()

    tool = JKPaintTool(canvas)

    def on_mouse_drag(event):
        tool.draw(event.x, event.y)

    canvas.bind("<B1-Motion>", on_mouse_drag)
    canvas.bind("<Button-1>", tool.reset)

    brush_scale = Scale(root, from_=1, to=20, orient="horizontal")
    brush_scale.pack()

    def change_brush():
        tool.brush = brush_scale.get()

    Button(root, text="Brush Size", command=change_brush).pack()

    def random_brush():
        tool.brush = random_brush_size()

    Button(root, text="Random Brush", command=random_brush).pack()

    Button(root, text="Clear", command=lambda: jk_clear_canvas(canvas)).pack()

    root.mainloop()
