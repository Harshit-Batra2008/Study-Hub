# Discrete Mathematics Study Notes (College Priority - P0)

> Status: Hosted on Study Hub. Pair with **MIT 6.042J: Mathematics for Computer Science** for full lectures, proofs, and problem sets.

## Overview
- **Covers**: Propositional and predicate logic, proof techniques, induction, sets, relations, functions, counting/combinatorics, recurrences, and basic graph theory.
- **Why it matters**: Directly underpins correctness proofs, loop invariants, Big-O recurrences, hashing, trees, and graphs.
- **Prerequisites**: High school algebra.
- **Outcomes**: Read and write clean proofs, count valid configurations accurately, solve standard recurrences, and apply basic graph invariants.

## 1. Logic & Truth Rules
- **Implication ($P \to Q$)**: False **only** when $P$ is True and $Q$ is False. Equivalent to $\neg P \lor Q$.
- **Converse**: $Q \to P$ (NOT equivalent to $P \to Q$!).
- **Contrapositive**: $\neg Q \to \neg P$ (ALWAYS logically equivalent to $P \to Q$!).
- **De Morgan's Laws**:
  - $\neg(P \land Q) \equiv \neg P \lor \neg Q$
  - $\neg(P \lor Q) \equiv \neg P \land \neg Q$
- **Negating quantifiers**:
  - $\neg(\forall x\, P(x)) \equiv \exists x\, \neg P(x)$
  - $\neg(\exists x\, P(x)) \equiv \forall x\, \neg P(x)$

## 2. Proof Techniques
1. **Direct proof**: Assume $P$, deduce $Q$ step by step.
2. **Contrapositive**: Assume $\neg Q$, prove $\neg P$.
3. **Proof by contradiction**: Assume $P \land \neg Q$, reach an impossible statement (e.g., $\sqrt{2}$ irrationality).
4. **Mathematical induction**:
   - **Base case**: Verify $P(n_0)$ holds.
   - **Inductive hypothesis**: Assume $P(k)$ holds for arbitrary $k \ge n_0$.
   - **Inductive step**: Prove $P(k+1)$ using $P(k)$.
5. **Strong induction**: Assume $P(n_0), P(n_0+1), \dots, P(k)$ all hold to prove $P(k+1)$ (used for prime factorization and tree/recursion proofs).

### Solved Example 1: Induction Sum Formula
Prove $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$ for all integers $n \ge 1$.
- **Base ($n=1$)**: LHS $= 1$, RHS $= 1(2)/2 = 1$. Holds.
- **Step**: Assume sum up to $k$ is $\frac{k(k+1)}{2}$. Add $(k+1)$:
  $$\frac{k(k+1)}{2} + (k+1) = (k+1)\left(\frac{k}{2} + 1\right) = \frac{(k+1)(k+2)}{2}.$$
  Holds for $k+1$. QED.

## 3. Sets, Relations & Functions
- **Power set**: If $|A| = n$, then $|\mathcal{P}(A)| = 2^n$.
- **Equivalence relation** on a set must be:
  1. **Reflexive**: $(a, a) \in R$
  2. **Symmetric**: $(a, b) \in R \implies (b, a) \in R$
  3. **Transitive**: $(a, b), (b, c) \in R \implies (a, c) \in R$.
- **Partial order**: Reflexive, **antisymmetric**, and transitive (models task dependencies / DAGs).
- **Functions**:
  - **Injective (1-to-1)**: $f(a) = f(b) \implies a = b$.
  - **Surjective (onto)**: Every codomain element is hit.
  - **Bijective**: Both injective and surjective (invertible).

## 4. Counting & Combinatorics
- **Product rule**: Sequential independent choices multiply ($m \times n$).
- **Sum rule**: Disjoint alternatives add ($m + n$).
- **Permutations (order matters)**: $P(n, k) = \frac{n!}{(n-k)!}$.
- **Combinations (order does NOT matter)**: $\binom{n}{k} = \frac{n!}{k!(n-k)!}$.
- **Stars and bars** (non-negative integer solutions to $x_1 + \dots + x_r = n$): $\binom{n + r - 1}{r - 1}$.
- **Pigeonhole principle**: Putting $n + 1$ items into $n$ boxes guarantees at least one box has $\ge 2$ items (explains hash collisions!).
- **Inclusion-Exclusion**: $|A \cup B| = |A| + |B| - |A \cap B|$.

### Solved Example 2: Distinct Subsets & Handshakes
How many edges does a complete simple graph $K_n$ have?
- Each edge chooses 2 distinct vertices (order does not matter): $\binom{n}{2} = \frac{n(n-1)}{2}$.

## 5. Recurrences & Algorithm Cost
- Linear scan / loop reduction: $T(n) = T(n-1) + O(1) \implies O(n)$.
- Binary search: $T(n) = T(n/2) + O(1) \implies O(\log n)$.
- Merge sort: $T(n) = 2T(n/2) + O(n) \implies O(n \log n)$.
- Naive Fibonacci: $T(n) = T(n-1) + T(n-2) + O(1) \implies O(\phi^n)$ (exponential!).
- **Master Theorem** quick pattern for $T(n) = aT(n/b) + \Theta(n^d)$ ($a \ge 1, b > 1$):
  - If $d < \log_b a$: $O(n^{\log_b a})$ (work dominated by leaves).
  - If $d = \log_b a$: $O(n^d \log n)$ (balanced across levels, e.g., Merge Sort).
  - If $d > \log_b a$: $O(n^d)$ (work dominated by root).

## 6. Graph Theory Basics
- **Simple graph**: $G = (V, E)$ with no self-loops or parallel edges.
- **Handshake Lemma**: $\sum_{v \in V} \deg(v) = 2|E|$ (so the number of odd-degree vertices is always even!).
- **Tree**: Connected acyclic graph. Always has $|E| = |V| - 1$ and a unique simple path between any two vertices.
- **Bipartite graph**: Vertices split into 2 sets with no edges inside a set (iff graph contains no odd cycle).
- **Directed Acyclic Graph (DAG)**: Admits a topological ordering.

## 7. Common Mistakes
1. Assuming $P \to Q$ implies $Q \to P$ (converse error).
2. Using permutations when order does not matter (overcounting by $k!$).
3. Skipping the base case (or wrong base case) in induction.
4. Forgetting that a disconnected graph with $|E| = |V| - 1$ is NOT a tree.

## 8. Quick Self-Check Questions
1. Negate: "Every student in the class passed every exam."
   - Answer: "There exists a student who did not pass at least one exam."
2. In a graph with 6 vertices and degrees 2, 2, 3, 3, 4, 4, how many edges are there?
   - Answer: Sum $= 18$, so $|E| = 18 / 2 = 9$.
3. What is $\binom{5}{2}$?
   - Answer: $5! / (2!3!) = 10$.

## External Resources
- MIT 6.042J: https://openlearninglibrary.mit.edu/courses/course-v1:OCW+6.042J+2T2019/about
- MIT 6.006 (applies recurrences & graphs): https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/
