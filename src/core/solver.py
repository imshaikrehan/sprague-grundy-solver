from typing import Any, Callable, Dict, List, Set, TypeVar, Hashable

State = TypeVar("State", bound=Hashable)
MoveGenerator = Callable[[State], List[State]]

def mex(values: Set[int]) -> int:
    """
    Compute the Minimum Excludant of a set of non-negative integers.
    
    The mex is the smallest non-negative integer that is not present in the set.
    """
    res = 0
    while res in values:
        res += 1
    return res

class GrundySolver:
    """
    A solver for computing Grundy values (nim-values) of impartial game positions.
    """

    def __init__(self, move_generator: MoveGenerator):
        self.move_generator = move_generator
        self._cache: Dict[State, int] = {}

    def clear_cache(self):
        self._cache = {}

    def compute_recursive(self, state: State) -> int:
        """
        Compute the Grundy value using recursion and memoization.
        Suitable for games with shallow state graphs.
        """
        if state in self._cache:
            return self._cache[state]

        successors = self.move_generator(state)
        if not successors:
            self._cache[state] = 0
            return 0

        child_values = {self.compute_recursive(s) for s in successors}
        g = mex(child_values)
        self._cache[state] = g
        return g

    def compute_iterative(self, root: State) -> int:
        """
        Compute the Grundy value using an iterative post-order DFS.
        Prevents stack overflow for deep state graphs.
        """
        # (state, is_processed)
        stack: List[tuple[State, bool]] = [(root, False)]

        while stack:
            state, processed = stack.pop()

            if state in self._cache and not processed:
                continue

            if processed:
                # All children have been computed and are in cache
                successors = self.move_generator(state)
                child_values = {self._cache[s] for s in successors}
                self._cache[state] = mex(child_values)
            else:
                successors = self.move_generator(state)
                if not successors:
                    self._cache[state] = 0
                else:
                    # Mark current node as processed (to be computed after children)
                    stack.append((state, True))
                    # Add children to stack
                    for s in successors:
                        if s not in self._cache:
                            stack.append((s, False))

        return self._cache[root]

    def solve(self, state: State, iterative: bool = True) -> int:
        """
        Entry point to solve a game state.
        """
        if iterative:
            return self.compute_iterative(state)
        return self.compute_recursive(state)
