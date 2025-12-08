# Lava & Aqua - Puzzle Game

**Lava & Aqua** is a captivating puzzle game built with PyGame that combines strategic thinking with AI-powered pathfinding algorithms. The game features dynamic elements where water and lava spread across the grid, creating challenging puzzles that must be solved by navigating from a start position to a goal while avoiding hazards.

## 🎮 Game Overview

Lava & Aqua is a grid-based puzzle game where players must navigate from a starting position (P) to a goal (G) while avoiding hazardous lava (L) and water (A) that spread dynamically. The game also includes pushable rocks (R), numbered blocks that countdown, and key collection mechanics.

## 🧩 Game Mechanics

- **Player Movement**: Navigate using arrow keys
- **Dynamic Elements**: Lava and water spread to adjacent empty cells each turn
- **Hazard Interaction**: Stepping in lava results in immediate loss
- **Pushable Objects**: Move rocks to clear paths
- **Key Collection**: Collect all keys before reaching the goal
- **Countdown Blocks**: Numbered blocks reduce each turn and eventually disappear
- **AI Solvers**: Built-in algorithms (BFS, DFS, UCS, A*) to automatically solve puzzles

## 🕹️ Controls

### Player Controls
- **Arrow Keys**: Move up, down, left, right
- **R**: Restart current level
- **Z**: Undo last move
- **Q**: Quit game
- **H**: Return to level selection screen

### AI Solvers (Press these keys to run the algorithm)
- **B**: Run BFS (Breadth-First Search)
- **D**: Run DFS (Depth-First Search)
- **U**: Run UCS (Uniform Cost Search)
- **A**: Run A* Algorithm

## 🏗️ Game Elements

- **P**: Player starting position
- **G**: Goal to reach
- **L**: Lava (hazardous, spreads to adjacent cells)
- **A**: Water/Aqua (spreads to adjacent cells)
- **B**: Block (obstacle)
- **#**: Wall (impassable)
- **R**: Rock (pushable)
- **K**: Key (must collect all keys before reaching goal)
- **Numbers (1-99)**: Countdown blocks that disappear after counting down
- **KL**: Key over lava
- **KA**: Key over water

## 🚀 Installation

1. **Clone the repository** (if available):
   ```bash
   git clone https://github.com/Mo-Ha-0/lava-aqua.git
   cd lava-aqua
   ```

2. **Install Python dependencies**:
   ```bash
   pip install pygame
   ```

3. **Run the game**:
   ```bash
   python main.py
   ```

   Or run a specific level:
   ```bash
   python main.py lvl1.txt
   ```

## 📁 Project Structure

```
Lava&Aqua/
├── main.py                 # Main game loop and entry point
├── Assets/                 # Game textures and images
│   ├── Aqua.jpg            # Water texture
│   ├── Block.png           # Block texture
│   ├── Goal.png            # Goal texture
│   ├── Lava.jpg            # Lava texture
│   ├── Player.jpg          # Player texture
│   └── Rock.png            # Rock texture
├── Game/                   # Game core modules
│   ├── actions.py          # Movement and action handling
│   ├── environment.py      # Environment dynamics and updates
│   ├── game_state.py       # Game state representation
│   ├── level_loader.py     # Level parsing and loading
│   └── scene.py            # Rendering and UI elements
├── Levels/                 # Level definition files
│   ├── lvl1.txt
│   ├── lvl10.txt
│   └── ...
└── Solvers/                # AI pathfinding algorithms
    ├── bfs.py              # Breadth-First Search
    ├── dfs.py              # Depth-First Search
    ├── ucs.py              # Uniform Cost Search
    ├── astar.py            # A* Algorithm
    └── helpers.py          # Helper methods used in other solvers
```

## 🔍 AI Solvers

The game includes four different pathfinding algorithms:

1. **BFS (Breadth-First Search)**: Finds the shortest path by exploring all possible moves level by level
2. **DFS (Depth-First Search)**: Explores as far as possible along each branch before backtracking
3. **UCS (Uniform Cost Search)**: Finds the lowest cost path by considering edge weights
4. **A* Algorithm**: Uses heuristics to efficiently find optimal paths

Each solver can be activated during gameplay to automatically solve the current puzzle and visualize the solution path.

## 🧠 Level Design

Levels are defined as text files with the following format:
- Each character is separated by a dash (-)
- The grid represents the initial game state
- Various elements can be combined in a single cell (e.g., KL for Key over Lava)

Example level format:
```
B-B-B-B-B-B-B-B-B-B-B-B-B-B-B-B
B-.-.-.-.-.-.-.-.-B-B-B-B-B-B-B
B-.-P-.-.-.-.-.-.-.-.-.-.-.-G-B
B-.-.-.-.-.-.-.-.-B-B-B-B-B-B-B
B-.-.-.-.-.-.-.-.-B-.-.-.-.-.-B
B-B-.-.-.-.-.-.-.-B-.-.-L-.-.-B
B-B-B-.-L-.-.-.-.-B-.-.-.-.-.-B
B-B-B-B-B-B-B-B-B-B-B-B-B-B-B-B
```

## 🤝 Contributing

Feel free to contribute by:
1. Reporting bugs
2. Suggesting new features
3. Creating new levels
4. Improving algorithms
5. Enhancing graphics and UI

## 📜 License

This project is open source and available under the MIT License.

## 🎯 Objective

Navigate from the starting position (P) to the goal (G) while collecting all keys (K) and avoiding hazards. Manage the spreading lava and water elements strategically, use rocks to block or fill gaps, and solve the puzzle efficiently.

---

**Enjoy the challenge of Lava & Aqua! Can you master all the levels?**