from typing import List, Tuple, Set

def nim_move_generator(state: int) -> List[int]:
    """Single-heap Nim: can reduce the heap to any size smaller than current."""
    return list(range(state))

def multi_pile_nim_generator(state: Tuple[int, ...]) -> List[Tuple[int, ...]]:
    """Multi-pile Nim: reduce any one heap to any size smaller than current."""
    moves = []
    heaps = list(state)
    for i, size in enumerate(heaps):
        for new_size in range(size):
            new_heaps = heaps[:]
            new_heaps[i] = new_size
            moves.append(tuple(new_heaps))
    return moves

def subtraction_game_generator(allowed_steps: Set[int]) -> callable:
    """Returns a move generator for a subtraction game with a set of allowed steps."""
    def generator(state: int) -> List[int]:
        moves = []
        for step in allowed_steps:
            if state >= step:
                moves.append(state - step)
        return moves
    return generator

def wythoff_move_generator(state: Tuple[int, int]) -> List[Tuple[int, int]]:
    """
    Wythoff's Game: 
    1. Reduce one heap.
    2. Reduce both heaps by the same amount.
    """
    moves = []
    h1, h2 = state
    
    # 1. Reduce one heap
    for i in range(h1):
        moves.append((i, h2))
    for j in range(h2):
        moves.append((h1, j))
        
    # 2. Reduce both heaps by same amount
    for k in range(1, min(h1, h2) + 1):
        moves.append((h1 - k, h2 - k))
        
    return moves
