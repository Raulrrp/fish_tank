import pygame

PIXEL_WIDTH = 620
PIXEL_HEIGHT = 620
CELL_SIDE_SIZE = 4
BG_COLOR = (58, 124, 165)

class Display:
    def __init__(self, fish, food):
        self.fish = fish
        self.food = food

    def drawAll(self, screen):
        # Draw all food entities
        for fd in self.food:
            px = fd.x * CELL_SIDE_SIZE
            py = fd.y * CELL_SIDE_SIZE
            size = fd.side_size * CELL_SIDE_SIZE
            pygame.draw.rect(screen, fd.color, (px, py, size, size))

        # Draw all fish entities
        for f in self.fish:
            px = f.x * CELL_SIDE_SIZE
            py = f.y * CELL_SIDE_SIZE
            size = f.side_size * CELL_SIDE_SIZE
            pygame.draw.rect(screen, f.color, (px, py, size, size))