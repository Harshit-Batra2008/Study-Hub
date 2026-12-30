# Chapter 4: Functions and Cardinality

> **Course alignment:** Standard university CS Discrete Structures (Domain/codomain/range and injective/surjective/bijective verified against DMOI3 Section 0.4; composition, inverses, floor/ceiling, and infinite cardinality/Cantor diagonalization aligned with MIT 6.042J Chapters 11 and 13 outline).

## 4.1 Definition, Domain, Codomain, and Range

A **function** $f : A \to B$ is a special binary relation $f \subseteq A \times B$ assigning to **every** input $a \in A$ **exactly one** output $f(a) \in B$:
$$\forall a \in A,\; \exists! b \in B \text{ such that } (a, b) \in f.$$

- **Domain** ($A$): the set of all valid inputs.
- **Codomain** ($B$): the set of all *allowable* outputs declared in the signature $f : A \to B$.
- **Range / Image** ($\text{im}(f) = \{f(a) : a \in A\} \subseteq B$): the set of outputs **actually hit**.
- **Preimage** of $b \in B$: $f^{-1}(\{b\}) = \{a \in A : f(a) = b\}$ (note: this notation denotes a *set*, even when $f$ has no inverse function!).

```text
   Domain A          Codomain B
  +-------+         +------------+
  |  a1 --+-------->| b1         |
  |  a2 --+----+--->| b2  (range)|
  |  a3 --+----+    | b3 (unused)|
  +-------+         +------------+
```
In the picture, the range is $\{b_1, b_2\}$, a **proper** subset of the codomain $\{b_1, b_2, b_3\}$.

**Two functions $f$ and $g$ are equal iff** they have the same domain, same codomain, and $f(a) = g(a)$ for all $a \in A$.

## 4.2 Injective, Surjective, and Bijective Functions

### Injective (One-to-One)
Every distinct input maps to a distinct output (no collisions):
$$\forall a_1, a_2 \in A,\; (f(a_1) = f(a_2) \implies a_1 = a_2)$$
(Equivalently, the contrapositive: $a_1 \ne a_2 \implies f(a_1) \ne f(a_2)$.)

- **Proof template:** Assume $f(a_1) = f(a_2)$ for arbitrary $a_1, a_2 \in A$. Simplify to obtain $a_1 = a_2$.
- **Disproof template:** Find two **distinct** inputs $a_1 \ne a_2$ with $f(a_1) = f(a_2)$.

### Surjective (Onto)
Every element of the codomain is hit ($\text{range}(f) = B$):
$$\forall b \in B,\; \exists a \in A \text{ such that } f(a) = b.$$

- **Proof template:** Fix an arbitrary $b \in B$. Solve $f(a) = b$ for $a$, **verify $a \in A$** (do not skip domain check!), and confirm $f(a) = b$.
- **Disproof template:** Exhibit one $b \in B$ such that no $a \in A$ satisfies $f(a) = b$.

### Bijective (One-to-One Correspondence)
A function is **bijective** iff it is **both injective and surjective**. Every $b \in B$ is hit by **exactly one** $a \in A$.

```text
  Injective only        Surjective only       Bijective (1-to-1 & onto)
   1 ---> a              1 ---> a              1 ---> a
   2 ---> b              2 ---> b              2 ---> b
          c              3 ----/               3 ---> c
```

### Worked Examples and Counterexamples (Codomain Matters!)

| Function | Injective? | Surjective? | Bijective? | Proof / Counterexample |
| --- | :-: | :-: | :-: | --- |
| $f : \mathbb{Z} \to \mathbb{Z}$, $f(n) = 3n$ | Yes | **No** | No | $3n_1 = 3n_2 \implies n_1 = n_2$. Fails onto: $1 \in \mathbb{Z}$ has no integer $n$ with $3n = 1$. |
| $g : \mathbb{Z} \to 3\mathbb{Z}$, $g(n) = 3n$ | Yes | **Yes** | **Yes** | Same rule, restricted codomain! Given $3k \in 3\mathbb{Z}$, pick $n = k \in \mathbb{Z}$. |
| $h : \mathbb{R} \to \mathbb{R}$, $h(x) = x^2$ | No | No | No | $h(-2) = h(2) = 4$ (not 1-to-1); $-1$ has no real square root (not onto). |
| $p : \mathbb{N} \to \mathbb{N}$, $p(n) = n^2$ | **Yes** | No | No | On $\mathbb{N}$, $n_1^2 = n_2^2 \implies n_1 = n_2$ (no negatives!). Still misses $2$. |
| $q : \mathbb{R} \to \mathbb{R}$, $q(x) = 2x + 1$ | Yes | Yes | Yes | $2x_1+1 = 2x_2+1 \implies x_1=x_2$; for any $y \in \mathbb{R}$, pick $x = (y-1)/2 \in \mathbb{R}$. |
| $r : \mathbb{Z} \to \mathbb{Z}$, $r(n) = 2n + 1$ | Yes | **No** | No | Misses every even integer (e.g., $y = 2$ gives $x = 1/2 \notin \mathbb{Z}$). |

### Finite Set Link (Counting Preview)
If $A$ and $B$ are finite sets and $f : A \to B$:
- If $f$ is injective, $|A| \le |B|$.
- If $f$ is surjective, $|A| \ge |B|$.
- If $f$ is bijective, $|A| = |B|$.
- **Bonus when $|A| = |B|$ (finite):** $f$ is injective $\iff f$ is surjective $\iff f$ is bijective! *(Fails for infinite sets: $f : \mathbb{N} \to \mathbb{N}$, $f(n) = n + 1$, is injective yet misses $0$!)*

## 4.3 Function Composition

Given $f : A \to B$ and $g : B \to C$, the **composition** $g \circ f : A \to C$ is defined by:
$$(g \circ f)(a) = g(f(a)) \quad \text{for all } a \in A.$$
*(Read right to left: apply $f$ first, then $g$.)*

- **Not commutative**: For $f(x) = x + 1$ and $g(x) = 2x$ on $\mathbb{R}$, $(g \circ f)(x) = 2x + 2$, whereas $(f \circ g)(x) = 2x + 1$.
- **Associative**: $(h \circ g) \circ f = h \circ (g \circ f)$ whenever domains/codomains match.

### Worked Proof 4.1: Composition Preserves Injectivity and Surjectivity
Let $f : A \to B$ and $g : B \to C$.
1. **If $f$ and $g$ are injective, then $g \circ f$ is injective.**
   Assume $(g \circ f)(a_1) = (g \circ f)(a_2)$, i.e., $g(f(a_1)) = g(f(a_2))$. Since $g$ is injective, $f(a_1) = f(a_2)$. Since $f$ is injective, $a_1 = a_2$. $\square$
2. **If $f$ and $g$ are surjective, then $g \circ f$ is surjective.**
   Let $c \in C$ be arbitrary. Because $g$ is surjective, $\exists b \in B$ with $g(b) = c$. Because $f$ is surjective, $\exists a \in A$ with $f(a) = b$. Then $(g \circ f)(a) = g(f(a)) = g(b) = c$. $\square$
3. **Corollary:** The composition of two bijections is a bijection.

*(Converse check: If $g \circ f$ is injective, $f$ must be injective, though $g$ need not be!)*

## 4.4 Inverse Functions (Invertible $\iff$ Bijective)

Let $\mathrm{id}_A : A \to A$ be the identity function $\mathrm{id}_A(a) = a$. A function $f : A \to B$ is **invertible** if there exists a function $g : B \to A$ (a two-sided inverse, written $f^{-1}$) such that:
$$g \circ f = \mathrm{id}_A \quad \text{and} \quad f \circ g = \mathrm{id}_B.$$

### Worked Proof 4.2: $f : A \to B$ Has an Inverse Iff $f$ Is Bijective
**($\implies$) Suppose $f$ has a two-sided inverse $g : B \to A$.**
- *Injective:* Assume $f(a_1) = f(a_2)$. Apply $g$ to both sides: $g(f(a_1)) = g(f(a_2))$. Since $g \circ f = \mathrm{id}_A$, $a_1 = a_2$.
- *Surjective:* Let $b \in B$ be arbitrary. Set $a = g(b) \in A$. Then $f(a) = f(g(b)) = \mathrm{id}_B(b) = b$.
Thus $f$ is bijective.

**($\Longleftarrow$) Suppose $f$ is bijective.**
Define $g : B \to A$ as follows: for each $b \in B$, since $f$ is surjective there exists at least one $a \in A$ with $f(a) = b$, and since $f$ is injective that $a$ is **unique**. Set $g(b) = a$. (So $g$ is a well-defined function.)
- For every $a \in A$, let $b = f(a)$. By definition of $g$, $g(b) = a$, so $(g \circ f)(a) = a$. Hence $g \circ f = \mathrm{id}_A$.
- For every $b \in B$, let $a = g(b)$. By definition of $g$, $f(a) = b$, so $(f \circ g)(b) = b$. Hence $f \circ g = \mathrm{id}_B$.

Thus $g$ is a two-sided inverse of $f$ (and is unique: if $h$ is another inverse, $h = h \circ \mathrm{id}_B = h \circ (f \circ g) = (h \circ f) \circ g = \mathrm{id}_A \circ g = g$). $\square$

### Computing an Inverse (Worked Example)
For $f : \mathbb{R} \to \mathbb{R}$, $f(x) = \frac{3x - 5}{2}$: set $y = \frac{3x - 5}{2}$, solve for $x$: $2y + 5 = 3x \implies x = \frac{2y + 5}{3}$. Check both directions:
- $f(f^{-1}(y)) = \frac{3((2y+5)/3) - 5}{2} = \frac{2y}{2} = y$.
- $f^{-1}(f(x)) = \frac{2((3x-5)/2) + 5}{3} = \frac{3x}{3} = x$.

## 4.5 Floor and Ceiling Functions

For any real number $x \in \mathbb{R}$:
- **Floor** ($\lfloor x \rfloor$): the **greatest integer $\le x$** (rounds down toward $-\infty$).
- **Ceiling** ($\lceil x \rceil$): the **least integer $\ge x$** (rounds up toward $+\infty$).

Examples (watch negative numbers!):
- $\lfloor 3.7 \rfloor = 3$, $\lceil 3.7 \rceil = 4$
- $\lfloor -3.7 \rfloor = -4$ (NOT $-3$!), $\lceil -3.7 \rceil = -3$
- $\lfloor 5 \rfloor = \lceil 5 \rceil = 5$

### Core Properties (for $x \in \mathbb{R}$, $n \in \mathbb{Z}$)
1. $\lfloor x \rfloor = n \iff n \le x < n + 1$
2. $\lceil x \rceil = n \iff n - 1 < x \le n$
3. $x - 1 < \lfloor x \rfloor \le x \le \lceil x \rceil < x + 1$
4. $\lfloor x + n \rfloor = \lfloor x \rfloor + n$ and $\lceil x + n \rceil = \lceil x \rceil + n$
5. $\lfloor -x \rfloor = -\lceil x \rceil$ and $\lceil -x \rceil = -\lfloor x \rfloor$
6. **Warning (non-linearity!):** In general, $\lfloor x + y \rfloor \ne \lfloor x \rfloor + \lfloor y \rfloor$. Counterexample: $x = y = 0.6 \implies \lfloor 1.2 \rfloor = 1 \ne 0 + 0 = 0$.

### CS Applications
- **Pages / buckets needed** for $N$ items of capacity $B$: $\lceil N / B \rceil$.
- **Bits needed** to represent $M$ distinct values ($M \ge 1$): $\lceil \log_2 M \rceil$ (e.g., $M = 100 \implies \lceil 6.64 \rceil = 7$ bits).
- **Binary heap parent index** (0-based): parent of node $i > 0$ is $\lfloor (i - 1) / 2 \rfloor$.
- **Binary search comparisons**: at most $\lfloor \log_2 n \rfloor + 1$ probes for an array of size $n$.

## 4.6 Cardinality and Countability

Two sets $A$ and $B$ have the **same cardinality**, written $|A| = |B|$, if there exists a **bijection** $f : A \to B$.

- **Finite**: $|A| = n$ if there is a bijection with $\{0, 1, \dots, n - 1\}$ (or $\emptyset$ for $n = 0$).
- **Countably infinite**: $|A| = |\mathbb{N}| = \aleph_0$ (aleph-null), meaning elements can be listed as an infinite sequence $a_0, a_1, a_2, \dots$
- **Countable**: either finite or countably infinite.
- **Uncountable**: infinite and NOT countable ($|A| > |\mathbb{N}|$).

### 1. $\mathbb{Z}$ Is Countably Infinite ($|\mathbb{Z}| = |\mathbb{N}|$)
Define $f : \mathbb{N} \to \mathbb{Z}$ (with $\mathbb{N} = \{0, 1, 2, \dots\}$) by listing $0, 1, -1, 2, -2, 3, -3, \dots$:
$$f(n) = \begin{cases} n / 2 & \text{if } n \text{ is even}, \\ -(n + 1) / 2 & \text{if } n \text{ is odd}. \end{cases}$$
Check: $f(0) = 0, f(1) = -1, f(2) = 1, f(3) = -2, f(4) = 2, \dots$
Every nonnegative integer $k \ge 0$ is hit uniquely by $n = 2k$, and every negative integer $-k$ ($k \ge 1$) is hit uniquely by $n = 2k - 1$. Thus $f$ is a bijection! (Even though $\mathbb{N} \subsetneq \mathbb{Z}$!)

### 2. $\mathbb{Q}^+$ and $\mathbb{Q}$ Are Countably Infinite
Arrange positive fractions $p/q$ in an infinite grid (row = numerator $p$, column = denominator $q$) and walk along finite diagonals, **skipping** unreduced fractions already seen:
```text
   1/1 -> 1/2    1/3 -> 1/4 ...
       /      /      /
   2/1    2/2    2/3    ...
   |   /      /
   3/1    3/2    ...
```
Listing sequence: $1/1,\; 1/2,\; 2/1,\; 3/1,\; (2/2\text{ skip}),\; 1/3,\; 1/4,\; 2/3,\; 3/2,\; 4/1, \dots$

Every positive rational $p/q$ in lowest terms appears at a finite position on diagonal $p + q$. Thus $|\mathbb{Q}^+| = |\mathbb{N}|$. Interleaving $0$ with positive and negative rationals ($0, q_0, -q_0, q_1, -q_1, \dots$) gives a bijection $\mathbb{N} \to \mathbb{Q}$, proving $\mathbb{Q}$ is countable!

*(Useful theorem: Cantor-Schröder-Bernstein states that if there exist injections $A \hookrightarrow B$ and $B \hookrightarrow A$, then $|A| = |B|$.)*

## 4.7 Uncountability of $\mathbb{R}$ (Cantor's Diagonalization Proof)

**Theorem (Cantor, 1891):** The open interval $(0, 1) \subset \mathbb{R}$ is uncountable (and therefore $\mathbb{R}$ itself is uncountable).

**Proof (by contradiction):** Suppose $(0, 1)$ were countable. Then there exists a complete list $r_0, r_1, r_2, \dots$ containing **every** real number in $(0, 1)$. Write each $r_i$ in decimal expansion $r_i = 0.d_{i0} d_{i1} d_{i2} d_{i3} \dots$ (using the terminating form whenever a choice exists, e.g., $0.5000\dots$ instead of $0.4999\dots$):

```text
   r_0 = 0 . [d_00]  d_01   d_02   d_03  ...
   r_1 = 0 .  d_10  [d_11]  d_12   d_13  ...
   r_2 = 0 .  d_20   d_21  [d_22]  d_23  ...
   r_3 = 0 .  d_30   d_31   d_32  [d_33] ...
```

Construct a brand-new real number $x = 0.c_0 c_1 c_2 c_3 \dots \in (0, 1)$ by modifying the diagonal digits:
$$c_i = \begin{cases} 2 & \text{if } d_{ii} \ne 2, \\ 7 & \text{if } d_{ii} = 2. \end{cases}$$

1. **Clearly $x \in (0, 1)$** (it lies strictly between $0.222\dots$ and $0.777\dots$).
2. **Avoids the $0.4999\dots = 0.5000\dots$ trap!** Because every digit $c_i$ is either $2$ or $7$ (never $0$ or $9$), $x$ has a **strictly unique** decimal expansion.
3. **Not on the list:** For every index $i \in \mathbb{N}$, $x$ differs from $r_i$ at digit position $i$ ($c_i \ne d_{ii}$), and since $x$'s expansion is unique, $x \ne r_i$ for ALL $i \in \mathbb{N}$!

This contradicts the assumption that $r_0, r_1, r_2, \dots$ contained every number in $(0, 1)$. Therefore $(0, 1)$ is uncountable, and since $(0, 1) \subseteq \mathbb{R}$, $\mathbb{R}$ is uncountable. $\square$

### Why CS Students Care: Uncomputable Problems Exist!
- Every computer program (in Python, C++, or a Turing machine) is a finite string over a finite alphabet, so the set of **all programs** is **countably infinite** ($|\mathbb{N}|$).
- The set of all decision problems (languages, i.e., $\mathcal{P}(\Sigma^*)$) has cardinality $|\mathcal{P}(\mathbb{N})| = |\mathbb{R}|$, which is **uncountable** (by an identical diagonalization argument!).
- Conclusion: Almost all mathematical problems have **no algorithm** to solve them!

## 4.8 Self-Check Practice Problems

1. Prove $f : \mathbb{R} \setminus \{2\} \to \mathbb{R} \setminus \{1\}$ defined by $f(x) = \frac{x + 3}{x - 2}$ is bijective, and find $f^{-1}(y)$.
   - Answer: **Injective**: if $\frac{x_1+3}{x_1-2} = \frac{x_2+3}{x_2-2}$, cross-multiplying gives $x_1 x_2 - 2x_1 + 3x_2 - 6 = x_1 x_2 - 2x_2 + 3x_1 - 6$, simplifying to $5x_1 = 5x_2 \implies x_1 = x_2$. **Surjective**: for any $y \in \mathbb{R} \setminus \{1\}$, solving $y = \frac{x+3}{x-2}$ gives $x(y - 1) = 2y + 3$, so $x = \frac{2y+3}{y-1}$. Check domain: $x \ne 2$ because $\frac{2y+3}{y-1} = 2 \implies 2y + 3 = 2y - 2$, impossible. Check image: $f(x) = \frac{(2y+3)+3(y-1)}{(2y+3)-2(y-1)} = \frac{5y}{5} = y$. Hence $f$ is bijective with inverse $f^{-1}(y) = \frac{2y + 3}{y - 1}$.
2. Prove $\lfloor x \rfloor + \lfloor x + \frac{1}{2} \rfloor = \lfloor 2x \rfloor$ for all $x \in \mathbb{R}$. *(Hint: write $x = n + \epsilon$ with $n \in \mathbb{Z}$, $0 \le \epsilon < 1$, and split cases $\epsilon < 1/2$ vs $\epsilon \ge 1/2$.)*
   - Answer: Write $x = n + \epsilon$ with $n = \lfloor x \rfloor \in \mathbb{Z}$ and $0 \le \epsilon < 1$. **Case 1 ($0 \le \epsilon < \frac{1}{2}$):** then $0 \le 2\epsilon < 1$ and $\frac{1}{2} \le \epsilon + \frac{1}{2} < 1$, so LHS $= n + n = 2n$ and RHS $= \lfloor 2n + 2\epsilon \rfloor = 2n$. **Case 2 ($\frac{1}{2} \le \epsilon < 1$):** then $1 \le 2\epsilon < 2$ and $1 \le \epsilon + \frac{1}{2} < \frac{3}{2}$, so LHS $= n + (n + 1) = 2n + 1$ and RHS $= \lfloor 2n + 2\epsilon \rfloor = 2n + 1$. Both cases match, so the identity holds for all $x \in \mathbb{R}$.
3. Prove that if $A$ is countable and $B$ is countable, then $A \times B$ is countable.
   - Answer: If either $A$ or $B$ is empty, $A \times B = \emptyset$ is finite (hence countable). Otherwise, list $A$ and $B$ as sequences $a_0, a_1, \dots$ and $b_0, b_1, \dots$ (finite or infinite). Define an injection $h : A \times B \to \mathbb{N}$ using Cantor's pairing function on indices: $h(a_i, b_j) = \frac{(i + j)(i + j + 1)}{2} + i$, which enumerates $\mathbb{N} \times \mathbb{N}$ along finite diagonals $(0,0), (0,1), (1,0), (0,2), (1,1), (2,0), \dots$ (skipping out-of-bounds indices if $A$ or $B$ is finite). Since $A \times B$ injects into $\mathbb{N}$, $A \times B$ is countable.
4. Explain in two sentences why Cantor's diagonalization uses digits $\{2, 7\}$ instead of $\{0, 9\}$.
   - Answer: Real numbers with terminating decimal expansions have two representations, one ending in all $0$s and another ending in all $9$s (for example, $0.5000\dots = 0.4999\dots$), so constructing $x$ with $0$ or $9$ could let $x$ equal some listed $r_i$ even though their diagonal digits differ. Choosing every digit of $x$ from $\{2, 7\}$ guarantees $x$ has a strictly unique decimal expansion (never ending in all $0$s or all $9$s), so $c_i \ne d_{ii}$ genuinely forces $x \ne r_i$ for every $i$.
