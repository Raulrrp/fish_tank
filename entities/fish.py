import random
import math
from logic.brain import Brain

class Fish:
    def __init__(self, x, y, color=(6, 64, 43), side_size=1, brain=None):
        self.x = x
        self.y = y
        self.color = color
        self.side_size = side_size
        self.steps_without_food = 0
        self.is_alive = True
        self.brain = brain if brain is not None else Brain()
        self.food_eaten = 0

    def get_nearest_food(self, food_list):
        if not food_list:
            return None
        return min(
            food_list,
            key=lambda f: (f.x - self.x) ** 2 + (f.y - self.y) ** 2
        )

    def construct_state(self, food_list):
        target = self.get_nearest_food(food_list)
        if target is None:
            return [0.0, 0.0]
        
        # Calculate normalized relative coordinates
        dx = (target.x - self.x)
        dy = (target.y - self.y)

        return [dx, dy]

    def decide_action(self, food_list):
        state = self.construct_state(food_list)
        return self.brain.forward(state)

    def step(self, action, grid_width, grid_height):
        # Execute movement action bounded to grid limits
        if action == 0:
            self.y = max(0, self.y - 1)
        elif action == 1:
            self.y = min(grid_height - 1, self.y + 1)
        elif action == 2:
            self.x = max(0, self.x - 1)
        elif action == 3:
            self.x = min(grid_width - 1, self.x + 1)

        self.steps_without_food += 1
        # Starvation check: death occurs after 5 consecutive steps without food
        if self.steps_without_food >= 15:
            self.is_alive = False

    def reproduce(self, grid_width, grid_height):
        # Reset starvation counter upon consuming food
        self.steps_without_food = 0

        # Generate mutated offspring brain without keeping an unmutated clone
        offspring_brain = self.brain.create_mutated_offspring(rate=0.2, scale=0.3)

        # Spawn offspring in an adjacent cell
        ox = max(0, min(grid_width - 1, self.x + random.choice([-1, 0, 1])))
        oy = max(0, min(grid_height - 1, self.y + random.choice([-1, 0, 1])))

        return Fish(ox, oy, color=self.color, side_size=self.side_size, brain=offspring_brain)

    # simplest fitness function
    def fitness(self):
        return self.food_eaten