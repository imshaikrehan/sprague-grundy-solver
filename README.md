# Sprague-Grundy Game Solver

> *"Every finite impartial game is equivalent to a Nim heap. The universe of games collapses to a single integer."*

This project is a mathematical exploration and computational implementation of the **Sprague-Grundy Theorem**. It provides a robust engine for solving any finite impartial game under the normal play convention by calculating its **Grundy value** (or nim-value).

## Mathematics

At the heart of this project is the discovery that impartial games (games where both players have the same moves from any position) possess a deep algebraic structure. 

- **mex (Minimum Excludant)**: The rule that determines the value of a position based on its successors.
- **Nim-sum (XOR)**: The operation that allows us to decompose complex "sum of games" into their individual components.
- **Sprague-Grundy Theorem**: The proof that every such game is isomorphic to a single Nim pile.

For a deeper dive, see our [Mathematical Foundations](./docs/foundations.md) document.

## Features

- **Recursive & Iterative Solvers**: Handles shallow games with clean recursion and deep state graphs with iterative post-order DFS to prevent stack overflows.
- **Retrograde Analysis**: Efficient $O(V+E)$ solver for games with a known, finite state space.
- **Game Composition**: Directly execute the Sprague-Grundy theorem by summing multiple independent games.
- **Example Games**: Built-in support for Nim, Subtraction games, and the beautiful Wythoff's Game.
- **Misère Play**: Includes specialized analysis for Misère Nim (where the last player to move loses).
- **Beautiful Analysis Reports**: Clear, structured output showing the "why" behind every winning strategy.

## Quickstart

Run the showcase script to see the solver in action:

```bash
python main.py
```

### Defining a Custom Game

You can define any impartial game by providing a move generator function:

```python
from core.solver import GrundySolver

# A custom game where you can subtract any perfect square
def square_subtraction_gen(n):
    moves = []
    i = 1
    while i*i <= n:
        moves.append(n - i*i)
        i += 1
    return moves

solver = GrundySolver(square_subtraction_gen)
print(f"G(20) = {solver.solve(20)}")
```

## Project Structure

- `src/core/`: The engine. Contains the solver logic, retrograde analysis, and misère play extensions.
- `src/games/`: Classic game implementations.
- `src/dsl/`: Game composition and instance management.
- `src/utils/`: Visualization and reporting tools.
- `docs/`: Theoretical background and proofs.
- `tests/`: Unit tests verifying the engine against analytical ground truth.

---

*Created with heart and a love for discrete mathematics.*
