import random
import sys
import time
import pygame

from entities.fish import Fish
from entities.food import Food
from entities.grid import Grid
from logic.brain import Brain
from presentation.display import BG_COLOR, Display, PIXEL_HEIGHT, PIXEL_WIDTH

WIDTH_CELLS = 155
HEIGHT_CELLS = 155
INITIAL_FISH_COUNT = 620
INITIAL_FOOD_COUNT = 780
FOOD_PER_TURN = 30
FOOD_EXPIRE_IN = 15
TURN_DURATION_SECONDS = 0.5

grid = Grid(WIDTH_CELLS, HEIGHT_CELLS)

# Initialize population with random brains
fish_population = [
    Fish(random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1))
    for _ in range(INITIAL_FISH_COUNT)
]

food_population = []

def generate_food(amount):
    for _ in range(amount):
        x = random.randint(0, WIDTH_CELLS - 1)
        y = random.randint(0, HEIGHT_CELLS - 1)
        food_population.append(Food(x, y))

generate_food(INITIAL_FOOD_COUNT)

pygame.init()
screen = pygame.display.set_mode((PIXEL_WIDTH, PIXEL_HEIGHT))
pygame.display.set_caption("Fish Control Experiment - Pure Random Breeding")
clock = pygame.time.Clock()

display = Display(fish_population, food_population)
last_turn_timestamp = time.time()
running = True

while running:
    current_time = time.time()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if current_time - last_turn_timestamp >= TURN_DURATION_SECONDS:
        generate_food(FOOD_PER_TURN)

         # Filter active items and build lookup in a single pass
        active_food = []
        food_lookup = {}

        for item in food_population:
            item.step()
            if item.steps_old < FOOD_EXPIRE_IN:
                active_food.append(item)
                pos = (item.x, item.y)
                if pos not in food_lookup:
                    food_lookup[pos] = []
                food_lookup[pos].append(item)
        
        # Copies the content without changing the original object in memory
        food_population[:] = active_food

        new_offspring = []
        survivors = []

        for fish in fish_population:
            action = fish.decide_action(food_population)
            fish.step(action, WIDTH_CELLS, HEIGHT_CELLS)

            current_pos = (fish.x, fish.y)

            if current_pos in food_lookup and food_lookup[current_pos]:
                eaten_item = food_lookup[current_pos].pop()
                food_population.remove(eaten_item)
                fish.food_eaten += 1
                
                # Reset hunger without using the standard mutate-reproduce method
                fish.steps_without_food = 0
                
                # Spawn offspring with a fresh, randomly initialized brain in an adjacent cell
                ox = max(0, min(WIDTH_CELLS - 1, fish.x + random.choice([-1, 0, 1])))
                oy = max(0, min(HEIGHT_CELLS - 1, fish.y + random.choice([-1, 0, 1])))
                random_brain = Brain()
                offspring = Fish(ox, oy, color=fish.color, side_size=fish.side_size, brain=random_brain)
                new_offspring.append(offspring)

            if fish.is_alive:
                survivors.append(fish)

        fish_population = survivors + new_offspring

        if not fish_population:
            fish_population = [
                Fish(random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1))
                for _ in range(INITIAL_FISH_COUNT)
            ]

        display.fish = fish_population
        display.food = food_population
        last_turn_timestamp = current_time

    screen.fill(BG_COLOR)
    display.drawAll(screen)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()