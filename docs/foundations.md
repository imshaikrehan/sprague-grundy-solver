# Mathematical Foundations of Combinatorial Games

> *"Mathematics is the art of giving the same name to different things."* — Henri Poincaré

This document serves as the theoretical bedrock for our Sprague-Grundy Solver. Before we touch the code, we must understand the algebraic structures that allow us to "solve" a game as if it were a simple number.

## 1. The Nature of the Games

We are concerned with **Impartial Games** under **Normal Play** conventions.

- **Impartial**: The available moves from any position depend only on the position itself, not on which player is moving. (Contrast this with Chess or Go, which are *Partizan*).
- **Normal Play**: The last player to move wins. Equivalently, the first player unable to move loses.

### 1.1 P-positions and N-positions

Every game state can be classified into one of two categories:
- **P-position (Previous player wins)**: The player who just moved to this position can force a win. In other words, the player whose turn it is now is in a losing position.
- **N-position (Next player wins)**: The player whose turn it is now can force a win.

**The Recursive Axioms:**
1. All terminal positions (no moves possible) are **P-positions**.
2. A position is an **N-position** if there is *at least one* move to a P-position.
3. A position is a **P-position** if *every* possible move leads to an N-position.

## 2. The mex Function

The **Minimum Excludant (mex)** is the engine of Sprague-Grundy theory. 
For a set of non-negative integers $S$, $\text{mex}(S)$ is the smallest non-negative integer not in $S$.

$$\text{mex}(\emptyset) = 0$$
$$\text{mex}(\{0, 1, 3\}) = 2$$

Algebraically, mex is how we collapse a set of potential future states into a single representative value for the current state.

## 3. Grundy Values (Nim-values)

The **Grundy value** (or nim-value, or nimber) $G(p)$ of a position $p$ is defined recursively:

$$G(p) = \text{mex}(\{ G(q) \mid p \to q \})$$

where $p \to q$ denotes a legal move from $p$ to $q$.

**The Core Insight:**
- $G(p) = 0 \iff p$ is a **P-position**.
- $G(p) > 0 \iff p$ is an **N-position**.

## 4. The Sprague-Grundy Theorem

This is the "Grand Unified Theory" of impartial games. 

**Theorem:** Every impartial game under the normal play convention is equivalent to a Nim pile of a certain size.

When we play a **disjunctive sum** of games (on each turn, a player chooses one sub-game and makes a move in it), the Grundy value of the sum is the **Nim-sum** (bitwise XOR) of the Grundy values of the components:

$$G(G_1 + G_2 + \dots + G_n) = G(G_1) \oplus G(G_2) \oplus \dots \oplus G(G_n)$$

### Why XOR?
The nimbers form a field of characteristic 2. In this field, addition is XOR. The Sprague-Grundy theorem essentially states there is a monoid isomorphism between the world of impartial games and the world of $(\mathbb{N}, \oplus)$.

## 5. First Principles: Nim

In a single-pile Nim game of size $n$, any move leads to a pile of size $k < n$.
By induction:
- $G(0) = \text{mex}(\emptyset) = 0$.
- $G(1) = \text{mex}(\{G(0)\}) = \text{mex}(\{0\}) = 1$.
- $G(n) = \text{mex}(\{G(0), G(1), \dots, G(n-1)\}) = n$.

Thus, a Nim pile of size $n$ has Grundy value $n$. This confirms the theorem's intuition: the "size" of the Nim pile *is* the Grundy value.

---

*This foundation allows us to treat complex games as simple integers. Our solver will be the tool that uncovers these hidden integers.*
