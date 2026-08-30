import numpy as np

class Brain:
    def __init__(self, input_dim=2, output_dim=4):
        self.input_dim = input_dim
        self.output_dim = output_dim
        # Initialize linear weights (4x2) and biases (4x1)
        self.w = np.random.uniform(-1.0, 1.0, (output_dim, input_dim))
        self.b = np.random.uniform(-1.0, 1.0, (output_dim, 1))

    def forward(self, state_vector):
        # Convert state vector to column matrix
        x = np.array(state_vector, dtype=float).reshape(-1, 1)
        # Linear forward pass: y = W * x + b
        y = np.dot(self.w, x) + self.b
        # Select action corresponding to maximum score (0=Up, 1=Down, 2=Left, 3=Right)
        return int(np.argmax(y))

    def create_mutated_offspring(self, rate=0.2, scale=0.3):
        # Create a new brain instance with mutated copies of parent matrices
        offspring_brain = Brain(self.input_dim, self.output_dim)
        offspring_brain.w = np.copy(self.w)
        offspring_brain.b = np.copy(self.b)

        # Apply random Gaussian mutations directly during reproduction
        for param in [offspring_brain.w, offspring_brain.b]:
            mask = np.random.rand(*param.shape) < rate
            param[mask] += np.random.normal(0.0, scale, size=param.shape)[mask]

        return offspring_brain