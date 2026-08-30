import random
import math

# Grid configuration constants
GRID_WIDTH = 20
GRID_HEIGHT = 20

# Matrix vector multiplication for neural network forward pass
def matrix_vector_multiply(matrix, vector):
    result = []
    for row in matrix:
        dot_product = sum(r * v for r, v in zip(row, vector))
        result.append(dot_product)
    return result

class Brain:
    def setup(self, input_size, output_size):
        # Initialize weight matrix with random floats between -1.0 and 1.0
        self.weights = [[random.uniform(-1.0, 1.0) for _ in range(input_size)] for _ in range(output_size)]

    def predict(self, inputs):
        # Compute dot product and select index of maximum value
        raw_outputs = matrix_vector_multiply(self.weights, inputs)
        return raw_outputs.index(max(raw_outputs))

class Herbivore:
    def setup(self, x, y):
        # Set spatial coordinates and physiological state
        self.x = x
        self.y = y
        self.energy = 50
        self.alive = True
        # Instantiate and configure brain network
        self.brain = Brain()
        self.brain.setup(2, 4)

    def get_action(self, food_dx, food_dy):
        # Forward propagate distance vector through neural network
        return self.brain.predict([food_dx, food_dy])

    def move(self, action):
        # 0: Up, 1: Down, 2: Left, 3: Right
        if action == 0 and self.y > 0:
            self.y -= 1
        elif action == 1 and self.y < GRID_HEIGHT - 1:
            self.y += 1
        elif action == 2 and self.x > 0:
            self.x -= 1
        elif action == 3 and self.x < GRID_WIDTH - 1:
            self.x += 1
        # Decrement energy per step and check life condition
        self.energy -= 1
        if self.energy <= 0:
            self.alive = False

class Simulation:
    def setup(self, num_herbivores, num_food):
        # Populate simulation environment with entities and targets
        self.herbivores = []
        for _ in range(num_herbivores):
            agent = Herbivore()
            agent.setup(random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            self.herbivores.append(agent)
            
        self.food_positions = [
            [random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1)]
            for _ in range(num_food)
        ]

    def find_nearest_food(self, agent):
        # Calculate displacement vector to closest food coordinate
        if not self.food_positions:
            return 0, 0
        closest = min(self.food_positions, key=lambda f: math.hypot(f[0] - agent.x, f[1] - agent.y))
        return closest[0] - agent.x, closest[1] - agent.y

    def step(self):
        # Process one discrete simulation tick for all living agents
        for agent in self.herbivores:
            if not agent.alive:
                continue
            dx, dy = self.find_nearest_food(agent)
            action = agent.get_action(dx, dy)
            agent.move(action)
            
            # Detect collision with food coordinate
            if [agent.x, agent.y] in self.food_positions:
                self.food_positions.remove([agent.x, agent.y])
                agent.energy += 30

# Initialize and run simulation directly without dunder execution guard
sim = Simulation()
sim.setup(5, 10)
sim.step()