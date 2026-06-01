from typing import Any, Dict, List, Tuple
from core.solver import GrundySolver

class GameInstance:
    """
    Represents a game instance defined via the DSL.
    """
    def __init__(self, name: str, move_generator: Any, initial_state: Any):
        self.name = name
        self.move_generator = move_generator
        self.initial_state = initial_state
        self.solver = GrundySolver(move_generator)

    def solve(self) -> int:
        return self.solver.solve(self.initial_state)

class GameSum:
    """
    A disjunctive sum of multiple game instances.
    G(A + B) = G(A) ^ G(B)
    """
    def __init__(self, games: List[GameInstance]):
        self.games = games

    def solve(self) -> int:
        res = 0
        for game in self.games:
            res ^= game.solve()
        return res

    def analyze(self):
        print("═══════════════════════════════════════")
        print(f"  GAME SUM ANALYSIS")
        print("═══════════════════════════════════════")
        total_xor = 0
        for i, game in enumerate(self.games):
            val = game.solve()
            print(f"  Component {i+1} ({game.name}): G = {val}")
            total_xor ^= val
        
        print(f"\n  Combined Value (XOR): {total_xor}")
        if total_xor > 0:
            print("  Result: FIRST PLAYER WINS")
        else:
            print("  Result: SECOND PLAYER WINS (Losing position)")
        print("═══════════════════════════════════════")

# Simple "Compiler" for a JSON-based Game Definition
# Example definition:
# {
#   "name": "Nim",
#   "type": "heap",
#   "initial": 7
# }
# {
#   "name": "Subtraction",
#   "type": "subtraction",
#   "initial": 21,
#   "allowed": [1, 2, 3]
# }

from games.impartial import nim_move_generator, subtraction_game_generator

def create_game_from_spec(spec: Dict[str, Any]) -> GameInstance:
    name = spec.get("name", "Unnamed Game")
    game_type = spec.get("type")
    initial = spec.get("initial")
    
    if game_type == "nim":
        return GameInstance(name, nim_move_generator, initial)
    elif game_type == "subtraction":
        allowed = set(spec.get("allowed", [1]))
        gen = subtraction_game_generator(allowed)
        return GameInstance(name, gen, initial)
    else:
        raise ValueError(f"Unknown game type: {game_type}")
