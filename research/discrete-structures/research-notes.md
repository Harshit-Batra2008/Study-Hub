# Discrete Structures - Research Notes

## 1. Syllabus Scope & Cross-Source Comparison

No user-specific college syllabus PDF is present in the workspace. Comparing **MIT 6.042J** (OCW Fall 2010 calendar/readings and OLL 2T2019 overview) against **Oscar Levin's DMOI3** shows where each primary source is strongest:

| Topic area | DMOI3 coverage (verified) | MIT 6.042J coverage (syllabus/calendar/readings) | Notes choice |
| --- | --- | --- | --- |
| Propositional logic & truth tables | Ch. 0.2, 3.1 (includes De Morgan, tautology, Modus Ponens) | Ch. 1 (Propositions) | Cover full connectives (incl. `\oplus`), laws, inference rules, and predicate logic with nested quantifiers |
| Proof techniques & induction | Ch. 2.5 (weak & strong induction, stamps), Ch. 3.2 (direct, contrapositive, contradiction, cases) | Lectures 1-3; Ch. 2 (Patterns of proof), Ch. 3 (Induction) | Include WOP intuition, FTA prime factorization proof, and the "all horses" fallacy |
| Sets, relations & partial orders | Ch. 0.3 covers sets only; **does not cover relations or posets** | Lecture 11 (Relations, partial orders, scheduling); Ch. 7 | Add full coverage of binary relations, equivalence relations/partitions, posets, Hasse diagrams, and topological sort |
| Functions & cardinality | Ch. 0.4 covers domain/codomain/range, injective, surjective, bijective | Ch. 11 (Cardinality rules), Ch. 13 (Infinite sets) | Add composition, inverse-iff-bijective proof, floor/ceiling, and Cantor diagonalization for `\mathbb{R}` |
| Counting, PIE & recurrences | Ch. 1.1, 1.3, 1.6 (PIE, derangements), Ch. 2.4 (characteristic roots incl. repeated) | Lectures 12-17; Ch. 9-12 (sums, asymptotics, divide-and-conquer, linear recurrences, counting) | Combine DMOI3 characteristic root method with CS-essential Pigeonhole Principle & Master Theorem intuition, plus a bridge to PnS |
| Graphs, trees & planar graphs | Ch. 4.1 (definitions, Handshake Lemma, bipartite), 4.2 (trees, `e = v - 1`, spanning trees), 4.3 (Euler `v - e + f = 2`, `K_5`, `K_{3,3}`), 4.5 (Euler vs Hamilton) | Lectures 6-10; Ch. 5-6 (Graph theory, directed graphs, coloring, matching, MST) | Cover undirected/directed, matrices vs lists, walks/trails/paths/cycles, trees, planar proofs, Euler vs Hamilton |
| Number theory & modular arithmetic | Ch. 5.2 (divisibility, Division Algorithm, remainder classes, congruence mod `n`; mentions Euclidean algorithm briefly) | Lectures 4-5 (Number theory I & II); Ch. 4 | Extend beyond DMOI3 with full Euclidean Algorithm, Bézout's identity, modular inverses, and Fermat's Little Theorem |
| Boolean algebra & K-maps | Not in DMOI3 main TOC | Not a standalone lecture in 6.042J Fall 2010 calendar (covered in digital logic courses) | Include as a brief, clearly labeled foundation/extension unit in Chapter 6 linking logic to CS hardware |

## 2. Extracted Core Definitions & Edge Cases

### A. Natural Numbers Convention: `0 \in \mathbb{N}` vs `1 \in \mathbb{N}`
- **DMOI3 (`sec_intro-sets.html`)** explicitly defines `\mathbb{N} = \{0, 1, 2, 3, \dots\}` (includes `0`). This aligns with Peano/set-theoretic foundations and CS indexing (0-based arrays, base cases starting at `n = 0`).
- **Alternative textbook convention** (many Indian university exams and older calculus/discrete texts) defines `\mathbb{N} = \{1, 2, 3, \dots\}` and writes `\mathbb{W}` or `\mathbb{Z}_{\ge 0}` for whole/non-negative integers.
- **Note policy**: Adopt `\mathbb{N} = \{0, 1, 2, 3, \dots\}` consistently (matching DMOI3) and state `\mathbb{Z}^+ = \{1, 2, 3, \dots\}` whenever `0` is excluded, while warning readers to verify their instructor's convention before exams.

### B. Congruence Modulo `n` Definitions
- **DMOI3 (`sec_addtops-numbth.html`)** defines `a \equiv b \pmod{n}` as "`a` and `b` have the same remainder when divided by `n`" (same remainder class), and explicitly notes the equivalent alternative definition used by many texts: `n \mid (a - b)`.
- **Edge case with negative numbers**: Under the Division Algorithm `a = qb + r` with `0 \le r < |b|`, `-7 = (-3)(3) + 2`, so `-7 \bmod 3 = 2` (NOT `-1` as in C/Java `%` remainder truncation!). Both definitions agree: `3 \mid (-7 - 2) = -9` and both `-7` and `2` yield remainder `2`.

### C. Weak Induction vs Strong Induction
- **Weak (ordinary) induction**: Assumes only `P(k)` to prove `P(k+1)`. Suffices when `P(k+1)` depends solely on its immediate predecessor (e.g., summation formulas, `e = v - 1` by removing one leaf).
- **Strong (complete) induction**: Assumes `P(n_0), P(n_0+1), \dots, P(k)` to prove `P(k+1)`. Needed when the decomposition jumps to arbitrarily smaller values (e.g., prime factorization splits `k+1 = ab` with `2 \le a, b \le k`, not `k`).
- **Stamp problem edge case**: DMOI3 `sec_seq-induction.html` uses 5-cent and 8-cent stamps (all amounts `\ge 28` cents; multiple base cases `28, 29, 30, 31, 32` when using weak-style step `+5`, or strong induction checking `k + 1 - 5`). In Chapter 2 we work the classic 4-cent and 5-cent problem (`n \ge 12`) in full and cross-reference the 5-cent/8-cent threshold `28`.
- **Logically equivalent**: Weak induction, strong induction, and the Well-Ordering Principle (every nonempty subset of `\mathbb{N}` has a least element) are logically equivalent on `\mathbb{N}`, even though strong induction often simplifies proof writing.

### D. Equivalence Relations vs Partial Orders vs Total Orders
- **Common trap**: Students confuse **antisymmetric** with "not symmetric".
  - A relation is **symmetric** if `(a, b) \in R \implies (b, a) \in R`.
  - A relation is **antisymmetric** if `(a, b) \in R \land (b, a) \in R \implies a = b`.
  - The identity relation `I_A = \{(a, a) : a \in A\}` is **both** symmetric and antisymmetric!
  - A relation like `\{(1,2), (2,1), (1,3)\}` on `\{1,2,3\}` is **neither** symmetric nor antisymmetric.
- **Equivalence relation**: Reflexive + symmetric + transitive (models "same bucket", partitions `A` into disjoint classes).
- **Partial order (poset)**: Reflexive + antisymmetric + transitive (models "comes before / divides / subset of"; allows incomparable pairs like `4` and `6` under `\mid`).
- **Total (linear) order**: Partial order where every pair is comparable (`a \le b` or `b \le a`).

### E. Functions: Domain/Codomain vs Range
- DMOI3 (`sec_intro-functions.html`) highlights that **surjectivity depends on the codomain**: `f(n) = 3n` as `f: \mathbb{Z} \to \mathbb{Z}` is injective and NOT surjective, whereas `f(n) = 3n` restricted to codomain `3\mathbb{Z}` is bijective!
- Similarly, `f(x) = x^2` is neither injective nor surjective as `\mathbb{R} \to \mathbb{R}`, injective but not surjective as `\mathbb{N} \to \mathbb{N}`, and bijective as `[0, \infty) \to [0, \infty)`.

### F. Graph Definitions & Non-Planarity Proofs
- DMOI3 `sec_gt-intro.html` defines a **simple graph** `G = (V, E)` where `V` is a nonempty set and `E` is a set of 2-element subsets of `V` (disallowing self-loops and parallel edges by definition), then introduces **multigraphs** for parallel edges (needed for Königsberg bridges!).
- **Handshake Lemma** (DMOI3 Lemma 4.1.5): holds for simple graphs and multigraphs (and pseudographs if a self-loop contributes `2` to its vertex's degree).
- **Euler's Formula** (`V - E + F = 2`) requires a **connected** planar graph drawing (for `c` components, `V - E + F = 1 + c`).
- **Non-planarity proofs** (DMOI3 Theorems 4.3.1 and 4.3.2):
  - `K_5`: `V = 5, E = 10 \implies F = 7`. Each face boundary has `\ge 3` edges, so `2E \ge 3F`, giving `20 \ge 21`, contradiction.
  - `K_{3,3}`: `V = 6, E = 9 \implies F = 5`. Because `K_{3,3}` is bipartite, it has no triangles (no 3-cycles), so each face boundary has `\ge 4` edges, giving `2E \ge 4F`, i.e., `18 \ge 20`, contradiction.

### G. Predicate Logic & Inference Rules Gap Note
- DMOI3 `sec_propositional.html` explicitly notes that a full treatment of predicate logic is beyond its scope. Chapter 1 supplies full coverage of quantifiers, nested quantifier ordering, negation rules, and core inference rules (Modus Ponens, Modus Tollens, Hypothetical Syllogism, Disjunctive Syllogism, Resolution) verified via truth tables and standard university CS convention.

### H. Master Theorem Regularity & Characteristic Root Edge Case
- Characteristic root technique requires a **linear, homogeneous** recurrence with **constant** coefficients.
- For repeated root `r` of multiplicity `2`, trying `r^n` alone yields only a 1-parameter family; `n r^n` supplies the second linearly independent solution, giving `a_n = c_1 r^n + c_2 n r^n`.
- In the Master Theorem `T(n) = a T(n/b) + f(n)` (`a \ge 1, b > 1`), Case 1 and Case 3 require a **polynomial gap** (`n^{\epsilon}` factor), not merely an asymptotic dominance (e.g., `T(n) = 2T(n/2) + n \log n` falls into the gap between standard Case 2 and Case 3; the extended Case 2 handles `\Theta(n^{\log_b a} \log^k n)`). Case 3 also requires the regularity condition `a f(n/b) \le c f(n)` for some `c < 1`.

### I. Cantor Diagonalization Decimal Representation Pitfall
- Naive proofs using digits `0`-`9` can accidentally construct an alternate representation of an already-listed number (e.g., `0.4999\dots = 0.5000\dots`). Avoiding `0` and `9` (for example, choosing `2` if `d_{ii} \ne 2` and `7` if `d_{ii} = 2`) makes the constructed decimal expansion strictly unique and closes the loophole cleanly.
