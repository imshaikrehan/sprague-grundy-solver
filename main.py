import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from core.solver import GrundySolver
from games.impartial import (
    nim_move_generator,
    multi_pile_nim_generator,
    subtraction_game_generator,
    wythoff_move_generator
)
from dsl.parser import GameInstance, GameSum
from utils.visualizer import print_game_report, print_welcome
from core.misere import solve_misere_nim, get_misere_winning_move

def main():
    print_welcome()
    
    # 1. Analyze a simple Subtraction Game
    # G has period 4 (0, 1, 2, 3, 0...) for S(1, 2, 3)
    sub_solver = GrundySolver(subtraction_game_generator({1, 2, 3}))
    print_game_report("Subtraction Game S(1,2,3)", 21, sub_solver)
    
    # 2. Analyze Wythoff's Game
    wythoff_solver = GrundySolver(wythoff_move_generator)
    print_game_report("Wythoff's Game", (3, 5), wythoff_solver)
    
    # 3. Demonstrate Game Sum (Sprague-Grundy Theorem in action)
    print("DEMONSTRATING GAME SUM: Nim[3,5] + Subtraction[7, {1,2,3}]")
    g1 = GameInstance("Nim Pile (3,5)", multi_pile_nim_generator, (3, 5))
    g2 = GameInstance("Subtraction(7)", subtraction_game_generator({1, 2, 3}), 7)
    
    game_sum = GameSum([g1, g2])
    game_sum.analyze()
    print("\n")
    
    # 4. Misere Nim
    print("═══════════════════════════════════════")
    print("  MISERE NIM ANALYSIS")
    print("═══════════════════════════════════════")
    heaps = (1, 1, 1)
    win = solve_misere_nim(heaps)
    print(f"  Heaps: {heaps}")
    print(f"  First player wins? {'YES' if win else 'NO'}")
    move = get_misere_winning_move(heaps)
    print(f"  Winning move: {move}")
    
    heaps2 = (3, 5, 7)
    win2 = solve_misere_nim(heaps2)
    print(f"\n  Heaps: {heaps2}")
    print(f"  First player wins? {'YES' if win2 else 'NO'}")
    move2 = get_misere_winning_move(heaps2)
    print(f"  Winning move: {move2}")
    print("═══════════════════════════════════════")

if __name__ == "__main__":
    main()
