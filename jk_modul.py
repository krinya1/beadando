class JKPaintTool:
    def __init__(self, canvas):
        self.canvas = canvas
        self.brush = 5
        self.prev_x = None
        self.prev_y = None

    def reset(self, event=None):
        self.prev_x = None
        self.prev_y = None

    def draw(self, x, y):
        if self.prev_x is not None and self.prev_y is not None:
            self.canvas.create_line(self.prev_x, self.prev_y, x, y, width=self.brush)
        self.prev_x = x
        self.prev_y = y

def jk_clear_canvas(canvas):
    canvas.delete("all")
