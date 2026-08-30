# FishTank:  Neural Network Fish Evolution Simulation

A real-time visual simulation of artificial fish evolving in a 2D environment. Fish navigate a grid world searching for food using simple neural network "brains" and can reproduce when they eat. The simulation supports both evolved intelligence (through mutation) and random breeding control experiments.

## 🎯 Project Overview

This project simulates a population of autonomous fish agents in a grid-based world. Each fish has a simple neural network brain that learns to navigate toward food through reproduction and mutation. The system includes:

- **Visual Display**: Real-time pygame rendering of fish (green) and food (colored particles)
- **Neural Brains**: 2-input, 4-output networks for directional decision-making
- **Evolution**: Genetic algorithms through mutation and reproduction
- **Persistence**: Save/load world states to JSON for long-term experiments
- **Control Experiments**: Random breeding mode for comparison with evolved intelligence

## 📁 Directory Structure

```
fish_tank/
├── main.py                              # Evolving simulation with evolution & persistence
├── main_random_breeding.py              # Control experiment: random breeding
├── provisional.py                       # Temporary/experimental code
│
├── entities/                            # Core game objects
│   ├── fish.py                          # Fish agent class with decision logic
│   ├── food.py                          # Food item class
│   └── grid.py                          # Grid coordinate system
│
├── logic/                               # AI and simulation mechanics
│   ├── brain.py                         # Neural network implementation
│   ├── initializer.py                   # Setup utilities
│   └── simulation.py                    # Simulation loop logic
│
├── presentation/                        # Visualization
│   └── display.py                       # Pygame rendering engine
│
└── world_snapshot*.json                 # Saved simulation states
    ├── world_snapshot.json              # Current state (auto-saved)
    ├── world_snapshot_trained.json      # Evolved population
    ├── world_snapshot_random.json       # Control experiment data
    └── world_snapshot_first_purge.json  # Checkpoint/archive
```

## 🎮 How It Works

### Entities

**Fish** (`entities/fish.py`)
- Position on 155×155 grid
- Neural network brain (2 input → 4 output)
- Movement: Up, Down, Left, Right
- Food counter and hunger tracking
- Color (default green, top performers highlighted red)
- Die after 15 turns without eating, when eating the countdown restarts

**Food** (`entities/food.py`)
- Randomly placed particles on grid
- Expires after 15 turns
- Consumed by fish for reproduction

**Grid** (`entities/grid.py`)
- 155×155 cell coordinate system
- Bounds checking for movement

### Neural Brain

**Brain** (`logic/brain.py`)
- Input layer: `[dx, dy]` - relative distance to nearest food
- Weights: 4×2 matrix (4 actions × 2 inputs)
- Biases: 4×1 vector
- Output: argmax of linear scores → action (0=Up, 1=Down, 2=Left, 3=Right)
- **Mutation mechanism**: Gaussian noise applied to weights/biases during reproduction

### Simulation Mechanics

**Main Loop** (`main.py`)
1. **Food Generation**: Spawn 30 new food items per turn
2. **Food Aging**: Remove expired food (>15 turns old)
3. **Fish Decision**: Each fish queries its brain using nearest food position
4. **Movement**: Execute action, bounded to grid
5. **Feeding & Reproduction**:
   - If fish reaches food: increment food counter, reset hunger
   - Create offspring with mutated brain in adjacent cell
   - Mutations: 20% of weights/biases get Gaussian noise (σ=0.3)
6. **Survival**: Fish with extreme hunger (15 turns without food) die
7. **Render**: Update display with current positions

**Turn Duration**: 0.5 seconds

### Control Experiment

**Random Breeding** (`main_random_breeding.py`)
- Identical setup to main, but offspring have **completely random brains**
- No evolution/learning occurs
- Used to validate that evolved version outperforms random baseline
- Saves to `world_snapshot_random.json`

### State Persistence

**Save Format** (`main.py`)
- JSON with full population state and food positions
- Includes brain weights/biases for each fish
- Tracks turn counter, food eaten per fish
- Auto-saves on exit

**Load Mechanism**
- On startup, loads `world_snapshot.json` if available
- Restores all fish with their trained brains
- Continues simulation from last turn

## 🚀 Getting Started

### Requirements
```
Python 3.8+
pygame
numpy
```

### Installation

```bash
# Navigate to project directory
cd fish_tank

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install pygame numpy
```

### Running the Simulation

**Evolved Simulation** (with learning):
```bash
python main.py
```
- Fish evolve smarter behavior through mutation and selection
- Progress is saved automatically
- Rerun to continue previous simulation

**Control Experiment** (random breeding):
```bash
python main_random_breeding.py
```
- Breeding is purely random (no evolution)
- Shows baseline behavior without learning
- Data saved separately for comparison

### Controls
- **Close Window** to exit and save state

## 📊 Configuration Parameters

Edit the top of `main.py` to adjust:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `WIDTH_CELLS` | 155 | Grid width |
| `HEIGHT_CELLS` | 155 | Grid height |
| `INITIAL_FISH_COUNT` | 620 | Starting population |
| `INITIAL_FOOD_COUNT` | 780 | Initial food particles |
| `FOOD_PER_TURN` | 30 | Food generation rate |
| `FOOD_EXPIRE_IN` | 15 | Food lifetime (turns) |
| `TURN_DURATION_SECONDS` | 0.5 | Simulation speed |
| `DEFAULT_FISH_COLOR` | (6, 64, 43) | Fish RGB color |
| `TOP_FISH_COLOR` | (255, 0, 0) | Highlight color |

## 🧠 Neural Network Details

### Brain Structure
- **Inputs**: Relative coordinates (dx, dy) to nearest food
- **Processing**: Linear layer (matrix multiply + bias)
- **Outputs**: 4 action scores
- **Decision**: argmax(scores) → best action

### Mutation Strategy
- **Rate**: 20% of parameters mutated per generation
- **Distribution**: Gaussian (mean=0, σ=0.3)
- **Effect**: Gradual behavioral drift toward better food-finding

### Evolutionary Pressure
- Fish that find food → reproduce
- Fish that starve → die
- Successful brains preserved through offspring
- Results in population-level improvement over generations

## 📈 Observations & Metrics

Monitor over time:
- **Population size** → Should reach equilibrium between births and deaths
- **Food consumption** → Increases as fish improve
- **Network weights** → Drift toward consistent values across population

### Expected Results
- **Evolved (main.py)**: Population learns to seek food efficiently, survival rate improves
- **Random (main_random_breeding.py)**: Chaotic, inefficient behavior; high death rate

## 🛠️ Project Structure Details

### `entities/`
- **fish.py**: Agent with state, decision-making, and step mechanics
- **food.py**: Simple positional objects with aging
- **grid.py**: Coordinate system and utility functions

### `logic/`
- **brain.py**: Neural network core (forward pass, mutation)
- **simulation.py**: Game rules and loop logic
- **initializer.py**: Population setup utilities

### `presentation/`
- **display.py**: Pygame rendering, screen dimensions, colors

## 🔍 Key Files to Understand First

1. **`main.py`** - Start here for overview of full simulation loop
2. **`logic/brain.py`** - Understanding the neural network
3. **`entities/fish.py`** - Agent behavior and decision-making
4. **`presentation/display.py`** - Visualization logic

## 💡 Ideas for Extension

- **Add sensors**: Fish can "see" nearby food/fish (expand input layer)
- **Energy system**: Fish consume energy while moving
- **Sexual dimorphism**: Different behaviors or colors
- **Predators**: Adversarial agents to drive evolution
- **Analytics dashboard**: Real-time metrics and graphs
- **Replay system**: Playback saved simulations
- **Genetic algorithms**: Crossover between best-performing brains

---

**Last Updated**: August 2026
