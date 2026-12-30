# Chapter 3: Sets and Relations

> **Course alignment:** Standard university CS Discrete Structures (Sets verified against DMOI3 Section 0.3; Relations, partial orders, Hasse diagrams, and scheduling aligned with MIT 6.042J Lecture 11 / Chapter 7 topic outline, since DMOI3 does not cover relations or posets).

## 3.1 Set Notation and Conventions

A **set** is an unordered collection of distinct objects called **elements** (or members). Order and repetition do not matter: $\{1, 2, 3\} = \{3, 1, 2\} = \{1, 1, 2, 3\}$.

- **Roster notation**: list elements explicitly, e.g., $A = \{2, 4, 6, 8\}$.
- **Set-builder notation**: specify a rule, e.g., $E = \{n \in \mathbb{Z} : n = 2k \text{ for some } k \in \mathbb{Z}\}$.
- **Membership**: $x \in A$ means $x$ is an element of $A$; $x \notin A$ means it is not.
- **Cardinality**: $|A|$ is the number of distinct elements in finite set $A$.

### Standard Number Sets (Watch the $\mathbb{N}$ Convention!)
| Symbol | Meaning |
| --- | --- |
| $\emptyset$ or $\{\}$ | Empty set, $|\emptyset| = 0$ |
| $U$ | Universal set (context-dependent) |
| $\mathbb{N}$ | Natural numbers: **$\{0, 1, 2, 3, \dots\}$** in DMOI3 and standard CS |
| $\mathbb{Z}^+$ | Positive integers: $\{1, 2, 3, \dots\}$ |
| $\mathbb{Z}$ | Integers: $\{\dots, -2, -1, 0, 1, 2, \dots\}$ |
| $\mathbb{Q}$ | Rational numbers: $\{p/q : p, q \in \mathbb{Z},\, q \ne 0\}$ |
| $\mathbb{R}$ | Real numbers |

> **Convention alert:** Some textbooks and Indian university syllabi define $\mathbb{N} = \{1, 2, 3, \dots\}$ and write $\mathbb{W}$ or $\mathbb{Z}_{\ge 0}$ when including $0$. These notes follow DMOI3 ($0 \in \mathbb{N}$), and explicitly write $\mathbb{Z}^+$ whenever $0$ is excluded. Always verify your course's convention before exams.

## 3.2 Subsets, Equality, and Power Sets

- **Subset**: $A \subseteq B \iff \forall x\, (x \in A \to x \in B)$.
- **Proper subset**: $A \subsetneq B \iff (A \subseteq B) \land (A \ne B)$.
- **Set equality**: $A = B \iff (A \subseteq B) \land (B \subseteq A)$. (Double-inclusion!)
- Always remember: $\emptyset \subseteq A$ for every set $A$ (vacuously true!), and $A \subseteq A$.

### Element-of ($\in$) vs Subset-of ($\subseteq$) Trap
For $S = \{1, \{2\}, \emptyset\}$:
- $1 \in S$ (**True**), $\{1\} \subseteq S$ (**True**), $\{1\} \in S$ (**False**).
- $\{2\} \in S$ (**True**), $2 \in S$ (**False**), $\{\{2\}\} \subseteq S$ (**True**).
- $\emptyset \in S$ (**True**, because $\emptyset$ is listed as an element!), AND $\emptyset \subseteq S$ (**True**, always!).
- Also, $\emptyset \ne \{\emptyset\}$: $|\emptyset| = 0$, whereas $|\{\emptyset\}| = 1$.

### Power Set $\mathcal{P}(A)$
The **power set** $\mathcal{P}(A)$ is the set of **all subsets** of $A$.
For $A = \{a, b\}$:
$$\mathcal{P}(A) = \{\emptyset,\, \{a\},\, \{b\},\, \{a, b\}\}, \qquad |\mathcal{P}(A)| = 4 = 2^2.$$

**Theorem:** For any finite set $A$ with $|A| = n$, $|\mathcal{P}(A)| = 2^n$.
**Proof (bit-string bijection / product rule):** Fix an ordering $a_1, \dots, a_n$ of $A$. Each subset $S \subseteq A$ corresponds uniquely to an $n$-bit string $(b_1, \dots, b_n)$ where $b_i = 1$ if $a_i \in S$ and $b_i = 0$ if $a_i \notin S$. There are $2$ choices for each of $n$ positions, giving $2^n$ subsets. $\square$

## 3.3 Set Operations, Venn Diagrams, and Identities

| Operation | Notation | Definition |
| --- | --- | --- |
| Union | $A \cup B$ | $\{x : x \in A \lor x \in B\}$ |
| Intersection | $A \cap B$ | $\{x : x \in A \land x \in B\}$ |
| Difference | $A \setminus B$ (or $A - B$) | $\{x : x \in A \land x \notin B\}$ |
| Complement | $\overline{A}$ (or $A^c$) | $\{x \in U : x \notin A\}$ |
| Symmetric difference | $A \oplus B$ | $(A \setminus B) \cup (B \setminus A) = \{x : x \in A \oplus x \in B\}$ |

```text
   Union (A U B)             Intersection (A n B)       Difference (A \ B)
  +-------------+           +-------------+           +-------------+
  |  (***###***)|           |  (   ###   )|           |  (***   )   |
  |  (* A # B *)|           |  ( A # B   )|           |  (* A ) B   |
  |  (***###***)|           |  (   ###   )|           |  (***   )   |
  +-------------+           +-------------+           +-------------+
```

Sets $A$ and $B$ are **disjoint** if $A \cap B = \emptyset$.

### Key Set Identities (Direct Parallel to Logic Laws!)
- **De Morgan's**: $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$
- **Distributive**: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ and $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$
- **Absorption**: $A \cup (A \cap B) = A$ and $A \cap (A \cup B) = A$
- **Difference rewrite**: $A \setminus B = A \cap \overline{B}$
- **Complement**: $A \cup \overline{A} = U$, $A \cap \overline{A} = \emptyset$, $\overline{\overline{A}} = A$

### Worked Double-Inclusion Proof: De Morgan's Law for Sets
**Claim:** $\overline{A \cup B} = \overline{A} \cap \overline{B}$.

**Proof:**
1. ($\subseteq$): Let $x \in \overline{A \cup B}$. Then $x \notin A \cup B$, meaning $\neg(x \in A \lor x \in B)$. By De Morgan's law in logic, $x \notin A \land x \notin B$. Thus $x \in \overline{A}$ and $x \in \overline{B}$, so $x \in \overline{A} \cap \overline{B}$.
2. ($\supseteq$): Let $x \in \overline{A} \cap \overline{B}$. Then $x \notin A$ and $x \notin B$, so $\neg(x \in A \lor x \in B)$, i.e., $x \notin A \cup B$. Hence $x \in \overline{A \cup B}$.

Since both inclusions hold, $\overline{A \cup B} = \overline{A} \cap \overline{B}$. $\square$

## 3.4 Cartesian Products

The **Cartesian product** of sets $A$ and $B$ is the set of ordered pairs:
$$A \times B = \{(a, b) : a \in A \land b \in B\}.$$
- **Order matters**: $(1, 2) \ne (2, 1)$, so generally $A \times B \ne B \times A$ (unless $A = B$, $A = \emptyset$, or $B = \emptyset$).
- **Size**: $|A \times B| = |A| \cdot |B|$.
- Example: $\{0, 1\} \times \{a, b\} = \{(0, a), (0, b), (1, a), (1, b)\}$ (size $2 \cdot 2 = 4$).
- Database link: SQL `CROSS JOIN` computes the Cartesian product of two tables.

## 3.5 Binary Relations and Representations

A **binary relation** $R$ from $A$ to $B$ is any subset $R \subseteq A \times B$. We write $a\,R\,b$ to mean $(a, b) \in R$.
A **relation on $A$** is a subset $R \subseteq A \times A$ (homogeneous relation).

### Example: Divisibility Relation on $A = \{1, 2, 3, 4\}$
Define $R = \{(a, b) \in A \times A : a \mid b\}$:
$$R = \{(1,1), (1,2), (1,3), (1,4), (2,2), (2,4), (3,3), (4,4)\}.$$

**Representation 1: Zero-One Matrix** $M_R$ (row = $a$, column = $b$; entry $1$ iff $(a, b) \in R$):
```text
      1  2  3  4
  1 [ 1  1  1  1 ]
  2 [ 0  1  0  1 ]
  3 [ 0  0  1  0 ]
  4 [ 0  0  0  1 ]
```

**Representation 2: Directed Graph (Digraph)** (vertex for each element of $A$, arrow $a \to b$ iff $(a, b) \in R$, self-loops for $(a, a)$):
```text
   (self-loops omitted here on 1,2,3,4 for readability, normally drawn at each vertex)
        4
       ^ ^
      /   \
     2     |
      ^    |
       \   |
        1 ---> 3
```
*(In the full digraph, every vertex $1, 2, 3, 4$ also carries a loop $x \to x$.)*

## 3.6 Properties of Relations on a Set $A$

| Property | Quantifier Definition | Matrix $M_R$ Signature | Digraph Signature | Example / Counterexample on $\{1,2,3\}$ |
| --- | --- | --- | --- | --- |
| **Reflexive** | $\forall a \in A,\; (a,a) \in R$ | All `1`s on main diagonal | Self-loop at **every** vertex | $\le$ is reflexive; $<$ is not |
| **Irreflexive** | $\forall a \in A,\; (a,a) \notin R$ | All `0`s on main diagonal | **No** self-loops anywhere | $<$ is irreflexive; $\{(1,1)\}$ is neither refl. nor irrefl. |
| **Symmetric** | $\forall a,b,\; (a,b) \in R \to (b,a) \in R$ | $M_R = M_R^T$ (mirror across diagonal) | Every arrow is two-way | $=$ and $\equiv \pmod n$ are symmetric |
| **Antisymmetric** | $\forall a,b,\; ((a,b) \in R \land (b,a) \in R) \to a = b$ | Never both $m_{ij}=1$ and $m_{ji}=1$ for $i \ne j$ | No two-way arrows between distinct vertices | $\le$ and $\mid$ (on $\mathbb{Z}^+$) are antisymmetric |
| **Transitive** | $\forall a,b,c,\; ((a,b) \in R \land (b,c) \in R) \to (a,c) \in R$ | Boolean product $M_R \odot M_R \le M_R$ | Every 2-step path $a \to b \to c$ has shortcut $a \to c$ | $\le, =, \mid$ are transitive; $\{(1,2),(2,3)\}$ is not |

### Crucial Trap: Symmetric vs Antisymmetric Are NOT Opposites!
- **Both symmetric AND antisymmetric**: $I_A = \{(a, a) : a \in A\}$ (equality). No distinct $a \ne b$ satisfy $(a, b) \in I_A$, so antisymmetry holds vacuously!
- **Neither symmetric NOR antisymmetric**: $R = \{(1, 2), (2, 1), (1, 3)\}$ on $\{1, 2, 3\}$.
  - Fails symmetric because $(1, 3) \in R$ but $(3, 1) \notin R$.
  - Fails antisymmetric because $(1, 2) \in R$ and $(2, 1) \in R$ yet $1 \ne 2$.

## 3.7 Equivalence Relations, Equivalence Classes, and Partitions

A relation $R$ on $A$ is an **equivalence relation** if it is:
1. **Reflexive**
2. **Symmetric**
3. **Transitive**

Given an equivalence relation $R$ on $A$ and $a \in A$, the **equivalence class** of $a$ is:
$$[a]_R = \{x \in A : (a, x) \in R\}.$$

### Worked Proof 3.1: Congruence Modulo $n$ Is an Equivalence Relation
For fixed integer $n \ge 1$, define $a \equiv b \pmod n \iff n \mid (a - b)$ on $\mathbb{Z}$.
1. **Reflexive:** For any $a \in \mathbb{Z}$, $a - a = 0 = n \cdot 0$, so $n \mid (a - a)$.
2. **Symmetric:** If $n \mid (a - b)$, then $a - b = nk$ for $k \in \mathbb{Z}$. Then $b - a = n(-k)$ with $-k \in \mathbb{Z}$, so $n \mid (b - a)$.
3. **Transitive:** If $n \mid (a - b)$ and $n \mid (b - c)$, write $a - b = nj$ and $b - c = nk$. Adding gives $a - c = (a - b) + (b - c) = n(j + k)$, so $n \mid (a - c)$.

Hence $\equiv \pmod n$ is an equivalence relation! For $n = 3$, the equivalence classes (remainder classes) are:
$$[0] = \{\dots, -3, 0, 3, 6, \dots\}, \quad [1] = \{\dots, -2, 1, 4, 7, \dots\}, \quad [2] = \{\dots, -1, 2, 5, 8, \dots\}.$$

### Partitions and the Fundamental Theorem
A **partition** of a nonempty set $A$ is a collection of nonempty, pairwise disjoint subsets $\{A_i\}$ whose union is all of $A$ ($\bigcup_i A_i = A$, and $A_i \cap A_j = \emptyset$ for $i \ne j$).

**Theorem (Equivalence Relations $\iff$ Partitions):**
- Every equivalence relation $R$ on $A$ partitions $A$ into its distinct equivalence classes (for any $a, b \in A$, either $[a]_R = [b]_R$ or $[a]_R \cap [b]_R = \emptyset$).
- Conversely, every partition $\{A_i\}$ of $A$ defines an equivalence relation: $(a, b) \in R \iff a$ and $b$ belong to the same block $A_i$.

## 3.8 Partial Orders (Posets) vs Total Orders

A relation $\preceq$ on $A$ is a **(non-strict) partial order** if it is:
1. **Reflexive**
2. **Antisymmetric**
3. **Transitive**

The pair $(A, \preceq)$ is called a **partially ordered set (poset)**. (A **strict** partial order like $<$ or $\subsetneq$ is irreflexive, asymmetric, and transitive.)

Elements $a, b \in A$ are **comparable** if $a \preceq b$ or $b \preceq a$; otherwise they are **incomparable**.
A **total (linear) order** is a partial order in which **every** pair of elements is comparable (e.g., $(\mathbb{R}, \le)$).

| Structure | Reflexive | Symmetric | Antisymmetric | Transitive | Comparable? | Example |
| --- | :-: | :-: | :-: | :-: | --- | --- |
| **Equivalence relation** | Yes | Yes | No (in general) | Yes | N/A (buckets) | $\equiv \pmod 3$ on $\mathbb{Z}$ |
| **Partial order (poset)** | Yes | No (in general) | Yes | Yes | Some pairs may be incomparable | $(D_{12}, \mid)$, $(\mathcal{P}(S), \subseteq)$ |
| **Total order** | Yes | No (in general) | Yes | Yes | Every pair comparable | $(\mathbb{Z}, \le)$ |

*(Notice: divisibility $\mid$ on **all of $\mathbb{Z}$** is NOT antisymmetric because $2 \mid -2$ and $-2 \mid 2$ yet $2 \ne -2$! Divisibility is a partial order only on $\mathbb{Z}^+$.)*

## 3.9 Hasse Diagrams and Extremal Elements

A **Hasse diagram** simplifies the digraph of a finite poset $(A, \preceq)$ in three steps:
1. Remove all **self-loops** (implied by reflexivity).
2. Remove all **transitive edges** $a \to c$ whenever there is a strictly intermediate $b$ with $a \prec b \prec c$ (keep only **covering** edges).
3. Orient all remaining edges **upward** and erase the arrowheads.

### Example Hasse Diagrams
```text
  Poset 1: (D_12, |) where D_12 = {1,2,3,4,6,12}      Poset 2: (P({a,b}), subseteq)
         12                                                 {a, b}
        /  \                                                 /  \
       4    6                                              {a}  {b}
        \  / \                                               \  /
         2    3                                               {}
          \  /
            1
```
In $(D_{12}, \mid)$: $4$ and $6$ are **incomparable**, because $4 \nmid 6$ and $6 \nmid 4$.

### Minimal, Maximal, Least, and Greatest Elements
Inside a poset $(A, \preceq)$:
- **Minimal**: $a$ has no element strictly below it (no $x \in A$ with $x \prec a$).
- **Maximal**: $a$ has no element strictly above it (no $x \in A$ with $a \prec x$).
- **Least (minimum)**: $a \preceq x$ for **all** $x \in A$. (Unique if it exists!)
- **Greatest (maximum)**: $x \preceq a$ for **all** $x \in A$. (Unique if it exists!)

**Example with multiple minimal/maximal elements and NO least/greatest:**
Consider $A = \{2, 3, 4, 6, 8, 12\}$ ordered by divisibility $\mid$ (just $D_{12}$ minus $1$ and $12$, plus $8$):
```text
      8       12
      |      /  \
      4-----+    6
      |         / \
      2--------+   3
```
- Minimal elements: $\{2, 3\}$ (two of them!). **Least element**: None! (Neither $2 \mid 3$ nor $3 \mid 2$.)
- Maximal elements: $\{8, 12\}$ (two of them!). **Greatest element**: None! (Neither $8 \mid 12$ nor $12 \mid 8$.)

## 3.10 Topological Sort Connection (CS Scheduling)

A **topological sort** (linear extension) of a finite poset $(A, \preceq)$ is a total ordering $a_1, a_2, \dots, a_n$ of all elements such that whenever $a_i \preceq a_j$ ($i \ne j$), $a_i$ appears **before** $a_j$.

Every finite nonempty poset has at least one minimal element, which yields **Kahn's Algorithm** for topological sorting (used in build systems like `make`, course prerequisites, and task DAGs):
1. Pick a minimal element $m$ (in-degree $0$ in the dependency DAG) and output it.
2. Delete $m$ and its outgoing edges from the poset.
3. Repeat until empty.

For $(D_{12}, \mid)$ above, both `1, 2, 3, 4, 6, 12` and `1, 3, 2, 6, 4, 12` are valid topological sorts (notice topological order is usually not unique). A directed graph admits a topological sort iff it is a **DAG** (directed acyclic graph; no cycles, matching antisymmetry + transitivity).

## 3.11 Self-Check Practice Problems

1. List all elements of $\mathcal{P}(\{1, \{2\}\})$. What is its cardinality?
   - Answer: $\mathcal{P}(\{1, \{2\}\}) = \{\emptyset,\, \{1\},\, \{\{2\}\},\, \{1, \{2\}\}\}$. Its cardinality is $2^2 = 4$ (note the extra braces around $\{2\}$ because $\{2\}$ itself is a single element of the set).
2. Let $A = \{1, 2, 3\}$ and $R = \{(1,1), (2,2), (3,3), (1,2), (2,1)\}$. Classify $R$ under all five properties. Is it an equivalence relation, a partial order, both, or neither? *(Equivalence relation; NOT a partial order since $(1,2)$ and $(2,1)$ violate antisymmetry.)*
   - Answer: **Reflexive**: yes ($(1,1),(2,2),(3,3) \in R$). **Irreflexive**: no. **Symmetric**: yes (the only non-diagonal pair $(1,2)$ has its reverse $(2,1)$ in $R$). **Antisymmetric**: no ($(1,2),(2,1) \in R$ with $1 \ne 2$). **Transitive**: yes (all 2-step paths stay inside $\{1,2\}$ or at $3$, whose pairs are all present). Therefore $R$ is an **equivalence relation only** (with equivalence classes $\{1, 2\}$ and $\{3\}$), not a partial order.
3. Prove using double inclusion that $A \setminus (B \cup C) = (A \setminus B) \cap (A \setminus C)$.
   - Answer: ($\subseteq$) Let $x \in A \setminus (B \cup C)$. Then $x \in A$ and $x \notin B \cup C$. By De Morgan's law, $x \notin B$ and $x \notin C$. Thus $x \in A \setminus B$ and $x \in A \setminus C$, so $x \in (A \setminus B) \cap (A \setminus C)$. ($\supseteq$) Let $x \in (A \setminus B) \cap (A \setminus C)$. Then $x \in A$, $x \notin B$, and $x \notin C$, so $\neg(x \in B \lor x \in C)$, i.e., $x \notin B \cup C$. Hence $x \in A \setminus (B \cup C)$. Both inclusions hold, so the two sets are equal.
4. Draw the Hasse diagram of $(\{1, 2, 3, 5, 6, 10, 15, 30\}, \mid)$ and compare its shape to $(\mathcal{P}(\{a,b,c\}), \subseteq)$ (they are isomorphic cubes!).
   - Answer: The Hasse diagram has 4 levels and 12 covering edges forming a 3D cube: bottom `1`; level 1 `{2, 3, 5}` (each connected down to `1`); level 2 `{6, 10, 15}` with covering edges `2-6`, `3-6`, `2-10`, `5-10`, `3-15`, `5-15`; top `30` (connected down to `6, 10, 15`). The bijection $\phi : \mathcal{P}(\{a,b,c\}) \to D_{30}$ defined by mapping $a \mapsto 2$, $b \mapsto 3$, $c \mapsto 5$ and taking products ($\emptyset \mapsto 1$, $\{a\} \mapsto 2$, $\{b\} \mapsto 3$, $\{c\} \mapsto 5$, $\{a,b\} \mapsto 6$, $\{a,c\} \mapsto 10$, $\{b,c\} \mapsto 15$, $\{a,b,c\} \mapsto 30$) satisfies $S_1 \subseteq S_2 \iff \phi(S_1) \mid \phi(S_2)$, so the two posets are order-isomorphic cubes.
