import json
import os
import random
import sys
import time
import numpy as np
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
SNAPSHOT_FILE = "world_snapshot.json"
DEFAULT_FISH_COLOR = (6, 64, 43)
TOP_FISH_COLOR = (255, 0, 0)

# Save entire environment and population to a readable JSON file
def save_world_snapshot(turn_count, fish_pop, food_pop, filename=SNAPSHOT_FILE):
    state = {
        "turn": turn_count,
        "food_positions": [[item.x, item.y] for item in food_pop],
        "fish_population": [
            {
                "x": fish.x,
                "y": fish.y,
                "food_eaten": fish.food_eaten,
                "steps_without_food": fish.steps_without_food,
                "weights": fish.brain.w.tolist(),
                "biases": fish.brain.b.tolist()
            }
            for fish in fish_pop
        ]
    }
    with open(filename, "w") as f:
        json.dump(state, f, indent=2)

# Load existing world state from JSON file
def load_world_snapshot(filename=SNAPSHOT_FILE):
    if not os.path.exists(filename):
        return None
    with open(filename, "r") as f:
        return json.load(f)

grid = Grid(WIDTH_CELLS, HEIGHT_CELLS)
saved_state = load_world_snapshot()
fish_population = []
food_population = []
turn_counter = 0

# Restore saved state or initialize a fresh simulation
if saved_state:
    turn_counter = saved_state.get("turn", 0)
    for pos in saved_state.get("food_positions", []):
        food_population.append(Food(pos[0], pos[1]))
    for fish_data in saved_state.get("fish_population", []):
        brain = Brain()
        brain.w = np.array(fish_data["weights"], dtype=float)
        brain.b = np.array(fish_data["biases"], dtype=float)
        fish = Fish(fish_data["x"], fish_data["y"], color=DEFAULT_FISH_COLOR, brain=brain)
        fish.food_eaten = fish_data.get("food_eaten", 0)
        fish.steps_without_food = fish_data.get("steps_without_food", 0)
        fish_population.append(fish)
else:
    for _ in range(INITIAL_FOOD_COUNT):
        food_population.append(Food(random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1)))
    for _ in range(INITIAL_FISH_COUNT):
        fish_population.append(Fish(random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1)))

def generate_food(amount):
    for _ in range(amount):
        x = random.randint(0, WIDTH_CELLS - 1)
        y = random.randint(0, HEIGHT_CELLS - 1)
        food_population.append(Food(x, y))



pygame.init()
screen = pygame.display.set_mode((PIXEL_WIDTH, PIXEL_HEIGHT))
pygame.display.set_caption("Fish Evolution Simulation - Mini World")
clock = pygame.time.Clock()

display = Display(fish_population, food_population)
last_turn_timestamp = time.time()
running = True

while running:
    current_time = time.time()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Save simulation state to disk before exiting
            save_world_snapshot(turn_counter, fish_population, food_population)
            running = False

    if current_time - last_turn_timestamp >= TURN_DURATION_SECONDS:
        turn_counter += 1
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
                offspring = fish.reproduce(WIDTH_CELLS, HEIGHT_CELLS)
                new_offspring.append(offspring)

            if fish.is_alive:
                survivors.append(fish)

        fish_population = survivors + new_offspring

        # Identify top 10 fittest fish and update display colors
        if fish_population:
            sorted_fish = sorted(fish_population, key=lambda f: f.fitness(), reverse=True)
            top_10 = set(sorted_fish[:10])
            for fish in fish_population:
                fish.color = TOP_FISH_COLOR if fish in top_10 else DEFAULT_FISH_COLOR

        if not fish_population:
            for _ in range(INITIAL_FISH_COUNT):
                fish_population.append(Fish(random.randint(0, WIDTH_CELLS - 1), random.randint(0, HEIGHT_CELLS - 1)))

        display.fish = fish_population
        display.food = food_population
        last_turn_timestamp = current_time

    screen.fill(BG_COLOR)
    display.drawAll(screen)
    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()