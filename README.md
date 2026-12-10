# Dominos

A two-player Dominoes game built with **Python and Object-Oriented Programming (OOP)**. Play against a computer opponent in a turn-based terminal game.

## Overview

The game uses a standard double-six domino set containing 28 tiles. At the start of a round, the tiles are generated, shuffled, and dealt between the human player and the computer. Players take turns matching a tile to either open end of the board.

## Features

- Standard double-six set (28 unique tiles).
- Random tile shuffling and dealing.
- Human player vs. computer opponent.
- Move validation for both ends of the board.
- Automatic tile orientation when placing a tile.
- Drawing from the remaining pile when no valid move is available.
- Win, blocked-game (draw) detection, and score calculation.
- Object-oriented structure with reusable classes and inheritance.

## Project Structure

| File | Responsibility |
| --- | --- |
| `main.py` | Runs the game loop, handles terminal input/output, and displays the final result. |
| `game.py` | Controls the game state, turns, move validation, tile placement, drawing, and end-game logic. |
| `tile_class.py` | Defines a domino tile, its values, matching, flipping, and display. |
| `DominoSet.py` | Generates the 28 tiles, shuffles them, deals the hands, and provides the remaining pile. |
| `player.py` | Base player class containing the hand and common player operations. |
| `classchild.py` | Defines `HumanPlayer` and `ComputerPlayer`, extending the base `Player` class. |
| `requirements.txt` | Lists the project's Python dependencies. |

## Getting Started

### Prerequisites

- Python 3
- Git

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/youssefibrahimahmed/Dominos.git
   cd Dominos
   ```

2. (Recommended) Create and activate a virtual environment:

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the listed dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run the Game

Start the game from the project root:

```bash
python main.py
```

Follow the terminal prompts to choose a tile by its displayed index and select the side where you want to play it. When you have no valid move, press Enter to draw or pass.

## How the Game Works

1. The game generates all 28 double-six domino tiles and shuffles them.
2. Each player receives 7 tiles; the remaining tiles form the draw pile.
3. The human player and computer take turns placing matching tiles on the left or right end of the board.
4. If a player has no valid move, they draw a tile when possible. If the pile is empty, the turn is skipped.
5. The round ends when a player runs out of tiles or the game is blocked (no remaining draw tiles and neither player can move).
6. If the game is blocked, the player with the lower total value in their remaining hand wins. Equal scores result in a draw.

## Built With

- **Python** — core language
- **Object-Oriented Programming** — classes, inheritance, and encapsulation
- **Random** — shuffling the domino set

## Current Version

This repository currently contains a **terminal-based game**. It is not yet a browser-based application, and the current `main.py` game loop requires interactive terminal input.
