import random
from entities.fish import Fish
from entities.food import Food

def environmentGenerator(grid, num_fish=100, num_food=100):
    fish = []
    food = []

    # Generate non-overlapping random coordinates for fish based on grid attributes
    for _ in range(num_fish):
        while True:
            x = random.randint(0, grid.width_cells - 1)
            y = random.randint(0, grid.height_cells - 1)
            if grid.is_empty(x, y):
                grid.occupy(x, y, entity_type=1)
                fish.append(Fish(x, y, (6, 64, 43), side_size=1))
                break

    # Generate non-overlapping random coordinates for food based on grid attributes
    for _ in range(num_food):
        while True:
            x = random.randint(0, grid.width_cells - 1)
            y = random.randint(0, grid.height_cells - 1)
            if grid.is_empty(x, y):
                grid.occupy(x, y, entity_type=2)
                food.append(Food(x, y, (255, 215, 0), side_size=1))
                break

    return fish, food