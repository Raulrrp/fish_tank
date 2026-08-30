class Food:
    def __init__(self, x, y, color=(255, 215, 0), side_size=1):
        # Coordinates in grid cell units
        self.x = x
        self.y = y
        self.color = color
        self.side_size = side_size
        self.steps_old = 0
        
    def step(self):
        self.steps_old += 1