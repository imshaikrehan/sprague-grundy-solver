from typing import List, Tuple

def solve_misere_nim(heaps: Tuple[int, ...]) -> bool:
    """
    Determines if the first player has a winning strategy in Misère Nim.
    In Misère play, the player who takes the last object LOSES.
    
    Strategy:
    1. If there is at least one heap of size > 1:
       - The first player wins if the XOR sum of all heaps is non-zero (normal play).
       - Exception: If a move can lead to a state where all heaps are size 1, 
         the player must choose a move that leaves an ODD number of heaps of size 1.
    2. If all heaps are of size 0 or 1:
       - The first player wins if there is an EVEN number of heaps of size 1.
    """
    xor_sum = 0
    for h in heaps:
        xor_sum ^= h
        
    large_heaps = [h for h in heaps if h > 1]
    
    if not large_heaps:
        # All heaps are 0 or 1
        num_ones = sum(1 for h in heaps if h == 1)
        return (num_ones % 2) == 0
    else:
        # Normal play strategy until we can move to a state where all heaps are 0 or 1
        return xor_sum != 0

def get_misere_winning_move(heaps: Tuple[int, ...]) -> Tuple[int, int]:
    """
    Returns (heap_index, new_size) for a winning move in Misère Nim.
    Returns (-1, -1) if no winning move exists.
    
    This function implements the Misère play adjustment to Bouton's Theorem,
    ensuring that when only one heap of size > 1 remains, the move results 
    in an odd number of heaps of size 1.
    """
    xor_sum = 0
    for h in heaps:
        xor_sum ^= h
        
    large_heaps_indices = [i for i, h in enumerate(heaps) if h > 1]
    
    if not large_heaps_indices:
        num_ones = sum(1 for h in heaps if h == 1)
        if num_ones % 2 == 1: # Losing position
            return (-1, -1)
        # We want to move to an odd number of ones. 
        # If we have an even number of ones, we can take one whole heap.
        for i, h in enumerate(heaps):
            if h == 1:
                return (i, 0)
        return (-1, -1)
    
    if len(large_heaps_indices) == 1:
        # Special case: we can move to an odd number of ones
        idx = large_heaps_indices[0]
        num_ones_others = sum(1 for i, h in enumerate(heaps) if h == 1 and i != idx)
        if num_ones_others % 2 == 0:
            # We want to leave an odd number of ones, so we leave 1
            return (idx, 1)
        else:
            # We want to leave an odd number of ones, so we leave 0
            return (idx, 0)
            
    # Standard normal play winning move
    if xor_sum == 0:
        return (-1, -1)
        
    for i, h in enumerate(heaps):
        target = h ^ xor_sum
        if target < h:
            return (i, target)
            
    return (-1, -1)
