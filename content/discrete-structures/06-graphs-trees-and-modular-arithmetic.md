# Chapter 6: Graphs, Trees, and Modular Arithmetic

> **Course alignment:** Standard university CS Discrete Structures (Graphs, Handshake Lemma, trees, planar graphs, Euler/Hamilton paths verified against DMOI3 Sections 4.1, 4.2, 4.3, 4.5; Divisibility/congruence verified against DMOI3 Section 5.2; extended Euclidean/modular inverse/FLT aligned with MIT 6.042J Lectures 4-5; brief Boolean Algebra & K-map unit clearly labeled as a Digital Logic foundation bridge).

## 6.1 Graph Terminology and Types

A **simple (undirected) graph** is an ordered pair $G = (V, E)$ where $V$ is a nonempty set of **vertices** (nodes) and $E$ is a set of 2-element subsets $\{u, v\} \subseteq V$ called **edges** (DMOI3 Section 4.1). No self-loops ($\{v, v\}$) and no parallel edges are allowed in a simple graph.

| Variant | Loops allowed? | Parallel edges? | Directed edges? | Typical CS example |
| --- | :-: | :-: | :-: | --- |
| Simple graph | No | No | No | Social friendship network |
| Multigraph | No | Yes | No | Königsberg bridges between banks/islands |
| Pseudograph | Yes | Yes | No | Full state-link diagram with self-links |
| Directed graph (digraph) | Optional | Optional | **Yes** $(u, v)$ | Web hyperlinks, dependency DAGs |
| Weighted graph | Optional | Optional | Optional | Road maps (edge weights = distance/cost) |

- **Adjacent**: $u$ and $v$ are adjacent if $\{u, v\} \in E$.
- **Degree** ($\deg(v)$): number of edges incident to $v$ (in a pseudograph, a self-loop counts twice toward $\deg(v)$).
- **Directed degrees**: **in-degree** $\deg^-(v)$ = incoming edges; **out-degree** $\deg^+(v)$ = outgoing edges.
- **Isomorphism**: Two graphs $G_1, G_2$ are isomorphic if there is a bijection between their vertex sets that preserves adjacency (same structure, different vertex labels).

## 6.2 The Handshake Lemma

**Lemma (Handshake Lemma, DMOI3 Lemma 4.1.5):** For any finite undirected graph $G = (V, E)$,
$$\sum_{v \in V} \deg(v) = 2|E|.$$

**Proof:** Count vertex-edge incidences $(v, e)$ where $v$ is an endpoint of edge $e$.
- Counting **by vertices**: vertex $v$ participates in $\deg(v)$ incidences, so the total is $\sum_{v \in V} \deg(v)$.
- Counting **by edges**: every edge $e = \{u, v\}$ has exactly **two** endpoints (a self-loop touches its vertex twice), contributing $2$ incidences, so the total is $2|E|$.
Since both count the exact same set, $\sum_{v \in V} \deg(v) = 2|E|$. $\square$

- **Corollary:** Every finite undirected graph has an **even** number of vertices of **odd** degree.
  - *Proof:* Split the sum into even-degree vertices (sum is even) and odd-degree vertices. Since total $2|E|$ is even, the sum of the odd degrees must be even, which requires an even number of odd terms. $\square$
- **Directed version:** $\sum_{v \in V} \deg^-(v) = \sum_{v \in V} \deg^+(v) = |E|$.

## 6.3 Special Graphs and Bipartite Characterization

| Graph | Notation | Vertices $|V|$ | Edges $|E|$ | Degree of each vertex |
| --- | :-: | :-: | :-: | --- |
| Complete graph | $K_n$ | $n$ | $\binom{n}{2} = \frac{n(n-1)}{2}$ | $n - 1$ |
| Cycle ($n \ge 3$) | $C_n$ | $n$ | $n$ | $2$ |
| Wheel ($n \ge 3$) | $W_n$ ($C_n$ + hub) | $n + 1$ | $2n$ | hub: $n$; rim: $3$ |
| Complete bipartite | $K_{m, n}$ | $m + n$ | $m \cdot n$ | $A$-side: $n$; $B$-side: $m$ |

```text
    K_4             C_4             W_4 (hub h)         K_{2,3}
   a---b           a---b              a---b            a1    a2
   |\ /|           |   |              |\ /|           /|\  /|\
   | X |           |   |              | h |          / | \/ | \
   |/ \|           d---c              |/ \|         b1  b2  b3
   d---c                              d---c
```

A graph $G = (V, E)$ is **bipartite** if $V$ can be partitioned into two disjoint sets $A$ and $B$ such that every edge joins one vertex in $A$ to one vertex in $B$ (no edges inside $A$ or inside $B$).
- **Characterization Theorem:** A graph is bipartite **iff** it contains **no odd-length cycle** (equivalently, it is **2-colorable**, testable in $O(|V| + |E|)$ time via BFS!). Thus $C_4, C_6$ are bipartite, while $C_3 = K_3$ and $C_5$ are not.

## 6.4 Graph Representations: Adjacency Matrix vs Adjacency List

Consider undirected graph $G$ with $V = \{0, 1, 2, 3\}$ and $E = \{\{0,1\}, \{0,2\}, \{1,2\}, \{2,3\}\}$:

**Adjacency Matrix** ($A[i][j] = 1$ iff $\{i, j\} \in E$; symmetric for undirected graphs):
```text
      0 1 2 3          Adjacency List:
  0 [ 0 1 1 0 ]         0 -> [1, 2]
  1 [ 1 0 1 0 ]         1 -> [0, 2]
  2 [ 1 1 0 1 ]         2 -> [0, 1, 3]
  3 [ 0 0 1 0 ]         3 -> [2]
```

| Operation / Metric | Adjacency Matrix | Adjacency List |
| --- | --- | --- |
| Space | $\Theta(|V|^2)$ | $\Theta(|V| + |E|)$ |
| Check if edge $(u, v)$ exists | **$O(1)$** | $O(\deg(u))$ |
| Iterate all neighbors of $u$ | $O(|V|)$ | **$O(\deg(u))$** |
| Best suited for | **Dense** graphs ($|E| \approx |V|^2$) | **Sparse** graphs ($|E| \ll |V|^2$) |

## 6.5 Walks, Trails, Paths, Cycles, and Connectivity

| Sequence $v_0, e_1, v_1, \dots, e_k, v_k$ | Repeated edges? | Repeated vertices? | Closed ($v_0 = v_k$)? |
| --- | :-: | :-: | :-: |
| **Walk** | Allowed | Allowed | Optional |
| **Trail** | **No** | Allowed | Optional |
| **Path** | **No** | **No** | No (except trivial) |
| **Circuit** (closed trail) | **No** | Allowed | **Yes** ($k \ge 1$) |
| **Cycle** (closed path) | **No** | Only $v_0 = v_k$ | **Yes** ($k \ge 3$ simple) |

- An undirected graph is **connected** if every pair of vertices has a path between them; maximal connected subgraphs are **connected components**.
- A digraph is **strongly connected** if for all $u, v$, there is a directed path $u \to^* v$ AND $v \to^* u$. It is **weakly connected** if its underlying undirected graph is connected.

## 6.6 Eulerian vs Hamiltonian Paths and Circuits

| Feature | Eulerian (edges!) | Hamiltonian (vertices!) |
| --- | --- | --- |
| Goal | Traverse every **edge** exactly once | Visit every **vertex** exactly once |
| Closed version | Euler circuit ($v_0 = v_k$) | Hamilton cycle ($v_0 = v_k$) |
| Easy criterion? | **Yes!** Exact degree check in $O(|V|+|E|)$ | **No** general easy iff test (NP-complete decision problem!) |
| Circuit condition (connected) | **Every vertex has even degree** | Sufficient (not necessary): Dirac ($n \ge 3$, all $\deg(v) \ge n/2$) |
| Open path condition (connected) | **Exactly 2 vertices have odd degree** (start & end there) | Check case-by-case / backtracking |

- **Königsberg Bridges (Euler, 1736):** Multigraph with 4 land masses of degrees $5, 3, 3, 3$ (four odd vertices!). Since $4 \notin \{0, 2\}$, **no** Euler path or Euler circuit exists! (Notice Handshake sum: $5+3+3+3 = 14 = 2 \times 7$ bridges.)
- **Contrast check:** $K_{2, 3}$ has vertex degrees $3, 3, 2, 2, 2$ (exactly 2 odd vertices, so it **has** an Euler path). It also has a Hamilton path (`b1-a1-b2-a2-b3`), yet **no** Hamilton cycle exists (any closed walk in a bipartite graph alternates parts and must have even length, whereas $|V(K_{2,3})| = 5$ is odd).

## 6.7 Trees and Spanning Trees

A **tree** is a **connected, acyclic** graph. A **forest** is any acyclic graph (a disjoint union of trees). A **leaf** is a vertex of degree $1$.

### Equivalent Characterizations of a Tree ($T$ with $|V| = n \ge 1$)
All six statements below are logically equivalent:
1. $T$ is connected and acyclic.
2. There is a **unique path** between every pair of distinct vertices (DMOI3 Prop 4.2.1).
3. $T$ is connected and $|E| = |V| - 1$.
4. $T$ is acyclic and $|E| = |V| - 1$.
5. $T$ is connected, and removing **any** edge disconnects $T$ (every edge is a bridge).
6. $T$ is acyclic, and adding **any** new edge creates a unique cycle.

### Worked Proof 6.1: Every Tree with $v \ge 2$ Vertices Has at Least Two Leaves
Let $P = (u_0, u_1, \dots, u_L)$ be a **longest path** in tree $T$ (exists since $T$ is finite and connected; $L \ge 1$ since $v \ge 2$). Consider endpoint $u_0$. It is adjacent to $u_1$. If $u_0$ had any other neighbor $w \ne u_1$:
- If $w$ is not on $P$, extending to $(w, u_0, \dots, u_L)$ produces a strictly longer path, contradiction!
- If $w$ is already on $P$, the edge $\{u_0, w\}$ plus the subpath on $P$ forms a **cycle**, contradicting acyclicity!
Thus $\deg(u_0) = 1$. By the same argument, $\deg(u_L) = 1$. Since $u_0 \ne u_L$, $T$ has at least two leaves. $\square$

### Worked Proof 6.2: Every Tree Satisfies $|E| = |V| - 1$ (DMOI3 Prop 4.2.4)
**Proof (by induction on $v = |V| \ge 1$):**
- **Base case ($v = 1$):** A single-vertex simple graph has $e = 0 = 1 - 1$ edges. Holds.
- **Inductive step:** Fix $k \ge 1$ and assume every tree with $k$ vertices has $k - 1$ edges. Let $T$ be any tree with $k + 1 \ge 2$ vertices. By Worked Proof 6.1, $T$ has a leaf $\ell$ with $\deg(\ell) = 1$. Remove $\ell$ and its single incident edge to obtain $T'$.
  - $T'$ is still **acyclic** (removing a vertex/edge cannot create a cycle).
  - $T'$ is still **connected** (no simple path between two other vertices can pass through a degree-1 leaf $\ell$).
  - Thus $T'$ is a tree with $k$ vertices! By IH, $|E(T')| = k - 1$. Adding back the deleted edge gives $|E(T)| = (k - 1) + 1 = k = (k + 1) - 1$.

By induction, $|E| = |V| - 1$ for every tree. $\square$

### Spanning Trees
A **spanning tree** of a connected graph $G$ is a subgraph containing **all** vertices of $G$ that is a tree (hence has exactly $|V| - 1$ edges). Every connected graph has at least one spanning tree (found in $O(|V| + |E|)$ by DFS or BFS; in weighted graphs, Prim's or Kruskal's algorithm finds a **Minimum Spanning Tree**).

## 6.8 Planar Graphs and Euler's Formula

A graph is **planar** if it can be drawn in the plane with **no crossing edges**. Such a drawing divides the plane into regions called **faces** $F$ (counting the unbounded **outer face**!).

**Euler's Formula (DMOI3 Section 4.3):** For any **connected** planar graph drawing with $V$ vertices, $E$ edges, and $F$ faces:
$$V - E + F = 2.$$
*(For a planar graph with $c$ connected components: $V - E + F = 1 + c$.)*

- *Quick check:* Cube graph ($V=8, E=12, F=6$): $8 - 12 + 6 = 2$. Tree ($E = V - 1$, $F = 1$ outer face): $V - (V-1) + 1 = 2$.
- *Induction sketch on $E$:* Starting from a spanning tree ($V - (V-1) + 1 = 2$), each additional edge splits one existing face into two, increasing both $E$ and $F$ by $1$, keeping $V - E + F$ constant at $2$!

### Edge Bound & Non-Planarity Proofs (DMOI3 Theorems 4.3.1 & 4.3.2)
In any connected simple planar graph with $V \ge 3$, every face boundary uses at least $3$ edges, and each edge borders at most $2$ faces (counted twice if a bridge). Let $B$ be the total face-boundary count: $3F \le B = 2E \implies F \le \frac{2}{3} E$. Plugging into $V - E + F = 2$ gives:
$$E \le 3V - 6.$$

1. **$K_5$ is non-planar:** $V = 5, E = 10$. If planar, Euler's formula gives $F = 2 - 5 + 10 = 7$. Then $3F = 21 \le 2E = 20$, **contradiction!** (Or directly: $10 \not\le 3(5) - 6 = 9$.)
2. **$K_{3,3}$ is non-planar:** $V = 6, E = 9$. Note $9 \le 3(6) - 6 = 12$ passes the rough bound! However, $K_{3,3}$ is **bipartite**, so it has **no 3-cycles (triangles)**; every face boundary has length $\ge 4$. If planar, $F = 2 - 6 + 9 = 5$, so $4F = 20 \le 2E = 18$, **contradiction!**

## 6.9 Modular Arithmetic and Number Theory Foundations

### Divisibility and the Division Algorithm (DMOI3 Section 5.2)
For any integers $a$ and $b$ ($b \ne 0$), there exist **unique** integers $q$ (quotient) and $r$ (remainder) such that:
$$a = qb + r, \qquad 0 \le r < |b|.$$
Watch negative $a$: $-7 = (-3)(3) + 2$, so $(-7) \bmod 3 = 2$ (NOT $-1$!).

### Congruence Modulo $n$ ($n \ge 1$)
$a \equiv b \pmod n \iff n \mid (a - b)$ (equivalently, $a$ and $b$ share the same remainder mod $n$).
If $a \equiv b \pmod n$ and $c \equiv d \pmod n$, then:
- $a + c \equiv b + d \pmod n$, $a - c \equiv b - d \pmod n$, $ac \equiv bd \pmod n$, and $a^k \equiv b^k \pmod n$ ($k \in \mathbb{N}$).
- **Division warning:** $2 \cdot 1 \equiv 2 \cdot 4 \pmod 6$, yet $1 \not\equiv 4 \pmod 6$! You may cancel $k$ from $ka \equiv kb \pmod n$ **only** when $\gcd(k, n) = 1$ (otherwise divide modulus $n$ by $\gcd(k, n)$).

### GCD and the Euclidean Algorithm
**Key lemma:** For $b > 0$, $\gcd(a, b) = \gcd(b, a \bmod b)$.
- *Proof sketch:* Write $a = qb + r$. Any common divisor $d$ of $a$ and $b$ divides $r = a - qb$, so $d$ divides $\gcd(b, r)$. Conversely, any common divisor $d$ of $b$ and $r$ divides $a = qb + r$, so $d$ divides $\gcd(a, b)$. Same common divisors $\implies$ same greatest common divisor! $\square$

**Worked Trace:** Compute $\gcd(252, 105)$:
- $252 = 2(105) + 42$
- $105 = 2(42) + 21$
- $42 = 2(21) + 0 \implies \gcd(252, 105) = \mathbf{21}$.

### Bézout's Identity, Extended Euclidean Algorithm, and Modular Inverse
**Bézout's Identity:** For integers $a, b$ not both zero, there exist integers $x, y$ such that $ax + by = \gcd(a, b)$.

**Worked Trace (finding $7^{-1} \bmod 26$):**
1. Forward Euclidean pass:
   - $26 = 3(7) + 5 \implies 5 = 26 - 3(7)$
   - $7 = 1(5) + 2 \implies 2 = 7 - 1(5)$
   - $5 = 2(2) + 1 \implies 1 = 5 - 2(2)$
   - $2 = 2(1) + 0 \implies \gcd(7, 26) = 1$.
2. Back-substitution:
   $$1 = 5 - 2(7 - 5) = 3(5) - 2(7) = 3(26 - 3(7)) - 2(7) = 3(26) - 11(7).$$
3. Reduce mod $26$: $-11 \cdot 7 \equiv 1 \pmod{26}$. Since $-11 \equiv 15 \pmod{26}$, we get **$7^{-1} \equiv 15 \pmod{26}$**.
   - Check: $7 \times 15 = 105 = 4(26) + 1 \equiv 1 \pmod{26}$!

**Rule:** A modular inverse $a^{-1} \bmod m$ exists (and is unique mod $m$) **iff** $\gcd(a, m) = 1$ ($a$ and $m$ are coprime).

### Fermat's Little Theorem (FLT)
If $p$ is **prime** and $p \nmid a$, then:
$$a^{p-1} \equiv 1 \pmod p, \qquad \text{and for all } a \in \mathbb{Z},\quad a^p \equiv a \pmod p.$$
- **Worked example:** Compute $3^{100} \bmod 7$. Since $7$ is prime and $7 \nmid 3$, FLT gives $3^6 \equiv 1 \pmod 7$. Write $100 = 6(16) + 4$:
  $$3^{100} = (3^6)^{16} \cdot 3^4 \equiv 1^{16} \cdot 81 \equiv 4 \pmod 7.$$
- **CS link:** FLT underpins **modular inverses mod prime $p$** ($a^{-1} \equiv a^{p-2} \pmod p$), primality heuristics, and (generalized to Euler's theorem $a^{\phi(n)} \equiv 1 \pmod n$ for $\gcd(a, n) = 1$) **RSA public-key cryptography**.

## 6.10 Extension / Foundation Unit: Boolean Algebra and Karnaugh Maps

> **Scope note:** Not covered in DMOI3 or the MIT 6.042J Fall 2010 calendar. Included briefly as a bridge connecting Chapter 1 propositional logic directly to **Digital Logic / Computer Organization**.

Boolean algebra translates propositional logic into binary switching algebra (`0 = F`, `1 = T`, $x' = \neg x$, $x \cdot y = x \land y$, $x + y = x \lor y$):

| Law | AND ($\cdot$) form | OR ($+$) form (dual) |
| --- | --- | --- |
| Identity / Annihilator | $x \cdot 1 = x$, $x \cdot 0 = 0$ | $x + 0 = x$, $x + 1 = 1$ |
| Complement / Idempotent | $x \cdot x' = 0$, $x \cdot x = x$ | $x + x' = 1$, $x + x = x$ |
| Distributive | $x(y + z) = xy + xz$ | $x + yz = (x + y)(x + z)$ |
| De Morgan | $(xy)' = x' + y'$ | $(x + y)' = x'y'$ |
| Absorption | $x(x + y) = x$ | $x + xy = x$ |

### Sum-of-Products (SOP) & 3-Variable Karnaugh Map (K-Map)
Any Boolean function $F(A, B, C)$ can be written in canonical **SOP** by OR-ing together the **minterms** (rows where $F = 1$).
For example, take $F(A, B, C) = \sum m(0, 2, 4, 5, 6)$:

Arrange columns in **Gray code** (`00, 01, 11, 10`) so adjacent cells (including wrap-around left-to-right!) differ by exactly **one** bit:
```text
           BC
        00  01  11  10
      +---+---+---+---+
  A=0 | 1 | 0 | 0 | 1 |   m0=1, m2=1
      +---+---+---+---+
  A=1 | 1 | 1 | 0 | 1 |   m4=1, m5=1, m6=1
      +---+---+---+---+
```
Group largest power-of-2 rectangles of `1`s (allowing wrap-around and overlap):
1. **Group 1 (4 wrap-around corners `{m0, m2, m4, m6}`):** $C = 0$ is constant while $A, B$ vary $\implies$ term **$C'$**.
2. **Group 2 (pair `{m4, m5}`):** $A = 1, B = 0$ are constant while $C$ varies $\implies$ term **$AB'$**.

**Minimized SOP:** $F(A, B, C) = C' + AB'$. *(Much cheaper in hardware gates than five 3-input minterms!)*

## 6.11 Self-Check Practice Problems

1. Can a simple graph on $7$ vertices have degree sequence $(6, 5, 4, 3, 2, 1, 1)$? *(Hint: The sum is $22$, which is even, yet Havel-Hakimi reduction deletes degree $6$ leaving $(4, 3, 2, 1, 0, 0)$, which is impossible because the vertex of degree $4$ needs $4$ nonzero neighbors while only $3$ exist! An even degree sum is necessary, not sufficient.)*
   - Answer: **No.** Although the degree sum $6 + 5 + 4 + 3 + 2 + 1 + 1 = 22$ is even, applying Havel-Hakimi removes $6$ and decrements the other $6$ degrees to $(4, 3, 2, 1, 0, 0)$; removing $4$ then yields $(2, 1, 0, 0, -1)$, which is impossible because a degree cannot be negative. (Equivalently, in $(4, 3, 2, 1, 0, 0)$ only $3$ other vertices have positive degree, so no vertex can have degree $4$.)
2. Prove a planar graph with $V = 10$ vertices and $3$ connected components satisfying $E = 9$ has how many faces? *(Check $V - E + F = 1 + c = 4 \implies 10 - 9 + F = 4 \implies F = 3$.)*
   - Answer: **$F = 3$ faces.** By the generalized Euler formula for a planar graph with $c$ connected components, $V - E + F = 1 + c$. Substituting $V = 10$, $E = 9$, and $c = 3$ gives $10 - 9 + F = 1 + 3 = 4$, hence $F = 3$.
3. Use the Extended Euclidean Algorithm to find $11^{-1} \bmod 26$. *(Verify $11 \times 19 = 209 = 8 \times 26 + 1 \implies 19$.)*
   - Answer: **$19$.** Forward pass: $26 = 2(11) + 4$, $11 = 2(4) + 3$, $4 = 1(3) + 1$, $3 = 3(1) + 0$, so $\gcd(11, 26) = 1$. Back-substitution: $1 = 4 - 3 = 4 - (11 - 2(4)) = 3(4) - 11 = 3(26 - 2(11)) - 11 = 3(26) - 7(11)$. Reducing mod $26$ gives $-7 \equiv 19 \pmod{26}$, so $11^{-1} \equiv 19 \pmod{26}$ (check: $11 \times 19 = 209 = 8(26) + 1 \equiv 1 \pmod{26}$).
4. Simplify $F(A, B, C) = \sum m(0, 1, 2, 3, 6)$ using a 3-variable K-map.
   - Answer: **$F(A, B, C) = A' + BC'$.** In Gray-code column order `BC = 00, 01, 11, 10`, row `A = 0` is `1, 1, 1, 1` (`m0, m1, m3, m2`) and row `A = 1` is `0, 0, 0, 1` (`m6`). Group the full top-row quad `{m0, m1, m2, m3}` to get $A'$, and the vertical pair `{m2, m6}` (constant $B = 1, C = 0$) to get $BC'$.
