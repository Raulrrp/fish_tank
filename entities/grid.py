import numpy as np

class Grid:
    def __init__(self, width_cells=175, height_cells=175):
        self.width_cells = width_cells
        self.height_cells = height_cells
        self.matrix = np.zeros((height_cells, width_cells), dtype=int)

    def is_empty(self, x, y):
        return self.matrix[y, x] == 0

    def occupy(self, x, y, entity_type=1):
        self.matrix[y, x] = entity_type

    def clear(self, x, y):
        self.matrix[y, x] = 0