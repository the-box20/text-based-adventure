Text-Based Adventure Game

    A deterministic, testable text-based adventure game engine in Python.
    Navigate rooms, pick up items, and explore your way to the treasure. Built with clean architecture: engine separated from I/O, fully testable, and extensible.

Features

    1.Rooms with descriptions, items, and exits
    2.Pick up items and manage inventory
    3.Deterministic game engine for tests and reproducibility
    4.CLI adapter for text input and output
    5.Win condition and game state tracking
    6.Fully testable with Pytest
    7.Easily extensible (locked doors, NPCs, combat)

Installation

Clone the repository:
    - git clone <repo-url>
    - cd Text_Bae_Adventure

Install dependencies (only Pytest needed for tests):

- pip install -r requirements.txt

How to Play
    - python run_adventure.py

Note: The game is pure Python and has no external runtime dependencies.

File Structure

    text-adventure/
    ├─ adventure.py        # Core game engine
    ├─ world.py            # Example game world definition
    ├─ run_adventure.py    # CLI adapter for playing
    ├─ tests/
    │  └─ test_adventure.py
    ├─ README.md