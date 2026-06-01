from typing import Dict, Any, List
from core.solver import GrundySolver

def print_game_report(name: str, state: Any, solver: GrundySolver):
    """
    Prints a structured report of the game analysis.
    """
    val = solver.solve(state)
    
    print(f"═══════════════════════════════════════")
    print(f"  GAME ANALYSIS: {name}")
    print(f"  Current Position: {state}")
    print(f"═══════════════════════════════════════")
    print(f"  Grundy Value (G): {val}")
    
    if val > 0:
        print(f"  Result: FIRST PLAYER WINS")
        # Find a winning move
        successors = solver.move_generator(state)
        winning_moves = []
        for s in successors:
            if solver.solve(s) == 0:
                winning_moves.append(s)
        
        if winning_moves:
            print(f"  Example Winning Move(s) to:")
            for m in winning_moves[:3]:
                print(f"    -> {m}")
            if len(winning_moves) > 3:
                print(f"    ... and {len(winning_moves)-3} more")
    else:
        print(f"  Result: SECOND PLAYER WINS (Losing position)")
    
    print(f"═══════════════════════════════════════\n")

def print_welcome():
    print("""
    ┌─────────────────────────────────────────┐
    │       SPRAGUE-GRUNDY GAME SOLVER        │
    │    Exploring the Algebra of Strategy    │
    └─────────────────────────────────────────┘
    """)
