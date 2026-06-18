from tkinter import Tk, BOTH, Canvas
from tkinter import *

class Window:
    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height

        self.root_widget = Tk()
        self.root_widget.title("Maze Solver")
        
        self.canvas_widget = Canvas(self.root_widget, bg="white", width=self.width, height=self.height)
        self.canvas_widget.pack(fill=BOTH, expand=True)
        self.running = False

        self.root_widget.protocol("WM_DELETE_WINDOW", self.close)
    
    def redraw(self):
        self.root_widget.update_idletasks()
        self.root_widget.update()

    def wait_for_close(self):
        self.running = True
        while self.running == True:
            self.redraw()
        print("Window closed...")

    def close(self):
        self.running = False

    def draw_line(self, line, fill_color: str = "black"):
        line.draw(self.canvas_widget, fill_color)
        

class Point:
    def __init__(self, x: int = 0, y: int = 0) -> None:
        self.x = x
        self.y = y


class Line:
    def __init__(self, Point1: Point, Point2: Point) -> None:
        self.Point1 = Point1
        self.Point2 = Point2

    def draw(self, canvas: Canvas, fill_color: str = "black"):
        x1 = self.Point1.x
        y1 = self.Point1.y
        x2 = self.Point2.x
        y2 = self.Point2.y
        canvas.create_line(x1, y1, x2, y2, fill=fill_color, width=2)


