from window import *
from cell import *
from maze import *

def main():
    win = Window(800, 800)

    num_rows = 10
    num_cols = 10
    margin = 50
    screen_x = 800
    screen_y = 800
    cell_size_x = (screen_x - 2 * margin) / num_cols
    cell_size_y = (screen_y - 2 * margin) / num_rows

    maze1 = Maze(margin, margin, num_rows, num_cols, cell_size_x, cell_size_y, win)
    maze1.solve()

    win.wait_for_close()

main()
