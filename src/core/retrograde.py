from collections import defaultdict, deque
from typing import Dict, List, Set, Iterable, Hashable, TypeVar, Callable
from .solver import mex

State = TypeVar("State", bound=Hashable)
MoveGenerator = Callable[[State], List[State]]

def retrograde_solve(all_states: Iterable[State], move_generator: MoveGenerator) -> Dict[State, int]:
    """
    Compute Grundy values for all states using retrograde analysis (backwards induction).
    
    This is O(V + E) and avoids recursive overhead. It is ideal when the entire
    state space is known or can be generated.
    """
    # Build the graph and reverse graph
    reverse_graph = defaultdict(list)
    out_degree = {}
    children = {}
    
    states_list = list(all_states)
    
    for s in states_list:
        succs = move_generator(s)
        children[s] = succs
        out_degree[s] = len(succs)
        for c in succs:
            reverse_graph[c].append(s)
            
    grundy = {}
    # Queue for states whose Grundy value is ready to be computed
    # A state is ready if all its successors have their Grundy values computed.
    ready = deque()
    
    # Terminal positions are ready immediately
    for s in states_list:
        if out_degree[s] == 0:
            grundy[s] = 0
            ready.append(s)
            
    while ready:
        curr = ready.popleft()
        
        # For all parents of this state
        for parent in reverse_graph[curr]:
            if parent in grundy:
                continue
                
            out_degree[parent] -= 1
            if out_degree[parent] == 0:
                # All children of parent are now in 'grundy'
                child_vals = {grundy[c] for c in children[parent]}
                grundy[parent] = mex(child_vals)
                ready.append(parent)
                
    return grundy
