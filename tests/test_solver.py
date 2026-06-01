import sys
import os
import math

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from core.solver import GrundySolver
from games.impartial import (
    nim_move_generator,
    multi_pile_nim_generator,
    subtraction_game_generator,
    wythoff_move_generator
)

def test_single_nim():
    solver = GrundySolver(nim_move_generator)
    for n in range(50):
        assert solver.solve(n) == n
    print("test_single_nim passed!")

def test_subtraction_game():
    # S({1, 2}) should have period 3: 0, 1, 2, 0, 1, 2...
    gen = subtraction_game_generator({1, 2})
    solver = GrundySolver(gen)
    for n in range(30):
        assert solver.solve(n) == n % 3
    print("test_subtraction_game passed!")

def test_wythoff():
    # Wythoff's losing positions (G=0) are (floor(n*phi), floor(n*phi^2))
    phi = (1 + math.sqrt(5)) / 2
    losing_positions = []
    for n in range(10):
        a = int(math.floor(n * phi))
        b = int(math.floor(n * phi**2))
        losing_positions.append((a, b))
        losing_positions.append((b, a))
        
    solver = GrundySolver(wythoff_move_generator)
    for pos in losing_positions:
        assert solver.solve(pos) == 0
    
    # Check some known non-losing positions
    assert solver.solve((1, 1)) != 0
    assert solver.solve((2, 2)) != 0
    print("test_wythoff passed!")

def test_multi_pile_nim():
    solver = GrundySolver(multi_pile_nim_generator)
    # G(a, b, c) = a ^ b ^ c
    assert solver.solve((3, 5, 7)) == (3 ^ 5 ^ 7)
    assert solver.solve((1, 2, 3)) == (1 ^ 2 ^ 3)
    assert solver.solve((10, 20, 30)) == (10 ^ 20 ^ 30)
    print("test_multi_pile_nim passed!")

if __name__ == "__main__":
    test_single_nim()
    test_subtraction_game()
    test_wythoff()
    test_multi_pile_nim()
