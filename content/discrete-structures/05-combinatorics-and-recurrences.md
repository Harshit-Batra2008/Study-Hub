# Chapter 5: Combinatorics and Recurrences

> **Course alignment:** Standard university CS Discrete Structures (Sum/product rules, permutations/combinations, and PIE verified against DMOI3 Sections 1.1, 1.3, 1.6; characteristic root recurrences verified against DMOI3 Section 2.4; Pigeonhole Principle, Master Theorem, and probability bridge aligned with MIT 6.042J Lectures 14-18 outline).

## 5.1 Sum (Additive) and Product (Multiplicative) Rules

- **Sum (Additive) Rule:** If task $A$ can be done in $m$ ways and task $B$ in $n$ ways, and $A$ and $B$ are **mutually exclusive (disjoint)**, then doing "$A$ **or** $B$" can be done in $m + n$ ways.
  - *Disjointness warning:* If $A$ and $B$ overlap, you double-count $A \cap B$ and must apply Inclusion-Exclusion (Section 5.4)!
- **Product (Multiplicative) Rule:** If task $A$ has $m$ choices and, **for each** choice of $A$, task $B$ has $n$ choices, then doing "$A$ **and then** $B$" can be done in $m \cdot n$ ways.

### Quick CS Counting Examples
- **Length-$n$ bit strings:** $2$ choices per bit $\implies 2^n$ strings.
- **Functions $f : A \to B$** (finite sets): each of $|A|$ inputs independently chooses from $|B|$ outputs $\implies |B|^{|A|}$ functions.
- **PIN codes of length 4** with digits `0-9`, no leading zero: $9 \cdot 10 \cdot 10 \cdot 10 = 9{,}000$.
- **Passwords of length 6 or 7** (26 lowercase letters): disjoint cases $\implies 26^6 + 26^7$.

## 5.2 Permutations and Combinations

| Selection Type (choose $k$ from $n$) | Order matters? | Repetition allowed? | Formula |
| --- | :-: | :-: | --- |
| Ordered tuple ($k$-strings) | Yes | Yes | $n^k$ |
| **$k$-permutation** $P(n, k)$ | **Yes** | No | $\frac{n!}{(n-k)!}$ |
| **$k$-combination** $\binom{n}{k} = C(n, k)$ | **No** | No | $\frac{n!}{k!(n-k)!}$ |
| Multiset / **Stars and Bars** | No | Yes | $\binom{n + k - 1}{k}$ |

*(Conventions: $0! = 1$, $P(n, 0) = 1$, $\binom{n}{0} = \binom{n}{n} = 1$, and $\binom{n}{k} = 0$ if $k < 0$ or $k > n$.)*

### Linking Counting to Functions (DMOI3 Section 1.3)
For finite sets $|A| = k$ and $|B| = n$:
- Number of **injective** functions $A \to B$: $P(n, k) = n(n-1)\cdots(n-k+1)$.
- Number of **bijective** functions $A \to B$ (when $k = n$): $n!$.
- Why divide by $k!$ in $\binom{n}{k}$? Each $k$-element subset can be ordered in $k!$ ways, so $P(n, k) = \binom{n}{k} \cdot k! \implies \binom{n}{k} = \frac{n!}{k!(n-k)!}$.

### Worked Examples
1. **Committee vs Slate:** Choosing President, VP, and Secretary from 10 students (order matters): $P(10, 3) = 10 \cdot 9 \cdot 8 = 720$. Choosing an unordered 3-person committee: $\binom{10}{3} = \frac{720}{6} = 120$.
2. **Anagrams of `DISCRETE`:** 8 letters with `E` repeated twice: $\frac{8!}{2!} = 20{,}160$ distinct permutations.
3. **Stars and Bars intuition:** Distributing $k = 5$ identical balls into $n = 3$ distinct bins corresponds to arranging 5 stars (`*`) and $n - 1 = 2$ dividers (`|`), e.g., `**|***|` $= (2, 3, 0)$. Count: $\binom{5 + 3 - 1}{5} = \binom{7}{2} = 21$.

## 5.3 Pascal's Identity and the Binomial Theorem

### Pascal's Identity
For all integers $1 \le k \le n - 1$:
$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}.$$

**Combinatorial Proof (double counting):** Count $k$-element subsets of $S = \{1, 2, \dots, n\}$.
- **LHS:** Directly $\binom{n}{k}$.
- **RHS:** Partition all $k$-subsets into two disjoint groups based on the special element $n$:
  1. Subsets **containing $n$**: must pick $k - 1$ more from $\{1, \dots, n-1\}$, giving $\binom{n-1}{k-1}$.
  2. Subsets **excluding $n$**: must pick all $k$ from $\{1, \dots, n-1\}$, giving $\binom{n-1}{k}$.
  By the Sum Rule, the total is $\binom{n-1}{k-1} + \binom{n-1}{k}$. Hence LHS = RHS. $\square$

```text
Pascal's Triangle (rows n = 0 to 5):
n=0:             1
n=1:           1   1
n=2:         1   2   1
n=3:       1   3   3   1
n=4:     1   4   6   4   1
n=5:   1   5  10  10   5   1
```

### Binomial Theorem
For any $x, y$ and integer $n \ge 0$:
$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^{n-k} y^k.$$
*(Intuition: expanding $(x+y)(x+y)\cdots(x+y)$ chooses $y$ from $k$ of the $n$ parentheses and $x$ from the remaining $n - k$, in $\binom{n}{k}$ ways.)*

- **Example:** $(2a - b)^3 = \binom{3}{0}(2a)^3 + \binom{3}{1}(2a)^2(-b) + \binom{3}{2}(2a)(-b)^2 + \binom{3}{3}(-b)^3 = 8a^3 - 12a^2b + 6ab^2 - b^3$.
- **Corollary 1 ($x = 1, y = 1$):** $\sum_{k=0}^n \binom{n}{k} = 2^n$ (total subsets of an $n$-element set).
- **Corollary 2 ($x = 1, y = -1$, $n \ge 1$):** $\sum_{k=0}^n (-1)^k \binom{n}{k} = 0$ (equal numbers of even-sized and odd-sized subsets!).

## 5.4 Principle of Inclusion-Exclusion (PIE)

When sets overlap, subtract intersections so no element is counted twice:

**Two sets:**
$$|A \cup B| = |A| + |B| - |A \cap B|$$

**Three sets:**
$$|A \cup B \cup C| = |A| + |B| + |C| - (|A \cap B| + |A \cap C| + |B \cap C|) + |A \cap B \cap C|$$

```text
          +---------+
          |    A    |
     +----+----+----+----+
     |    |A^B |    |    |
     | B  +----+ C  |    |   (triple center A^B^C is added 3x,
     |    |B^C |    |    |    subtracted 3x, then added back +1x!)
     +----+----+----+----+
```

### Worked Example 5.1: Divisibility in $\{1, 2, \dots, 100\}$
How many integers from $1$ to $100$ are divisible by $2$, $3$, **or** $5$?
Let $A_d = \{k \in \{1, \dots, 100\} : d \mid k\}$, so $|A_d| = \lfloor 100/d \rfloor$:
- Singles: $|A_2| = 50$, $|A_3| = 33$, $|A_5| = 20$. (Sum $= 103$)
- Pairs: $|A_2 \cap A_3| = |A_6| = 16$, $|A_2 \cap A_5| = |A_{10}| = 10$, $|A_3 \cap A_5| = |A_{15}| = 6$. (Sum $= 32$)
- Triple: $|A_2 \cap A_3 \cap A_5| = |A_{30}| = 3$.

$$|A_2 \cup A_3 \cup A_5| = 103 - 32 + 3 = 74.$$
Consequently, $100 - 74 = 26$ integers in $\{1, \dots, 100\}$ are divisible by none of $2, 3, 5$.

### Brief Extension: Derangements ($D_n$)
A **derangement** is a permutation of $\{1, \dots, n\}$ where **no** element stays in its original spot ($\pi(i) \ne i$ for all $i$). Applying general PIE to $E_i = \{\pi : \pi(i) = i\}$ gives:
$$D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} \approx \frac{n!}{e}.$$
Check: $D_1 = 0, D_2 = 1, D_3 = 2, D_4 = 9$.

## 5.5 The Pigeonhole Principle (PHP)

- **Basic PHP:** If $n + 1$ (or more) pigeons are placed into $n$ pigeonholes, at least one hole contains **at least $2$** pigeons.
- **Generalized PHP:** If $N$ objects are placed into $k$ boxes ($k \ge 1$), at least one box contains at least $\lceil N / k \rceil$ objects.
  - *Quick contradiction proof:* If every box held at most $\lceil N/k \rceil - 1$ objects, the total would be at most $k(\lceil N/k \rceil - 1) < k(N/k) = N$, impossible!

### Worked CS & Math Examples
1. **Hash collisions:** Hashing $N = 10{,}001$ keys into a table of size $k = 10{,}000$ guarantees at least one bucket has $\ge 2$ colliding keys. More generally, $50$ keys in $12$ buckets guarantee some bucket has $\ge \lceil 50/12 \rceil = 5$ keys.
2. **Same remainder mod $m$:** Among any $m + 1$ integers, at least two have the same remainder when divided by $m$ (boxes = remainders $\{0, 1, \dots, m-1\}$), so their difference is divisible by $m$.
3. **Subsets dividing one another (classic proof!):** Given any $n + 1$ integers chosen from $\{1, 2, \dots, 2n\}$, one must divide another.
   - *Proof:* Factor out all powers of $2$ from each chosen integer: write $x_i = 2^{e_i} \cdot m_i$, where $m_i$ is **odd** and $1 \le m_i \le 2n - 1$. There are only $n$ odd integers in $\{1, \dots, 2n\}$ (the pigeonholes!), yet $n + 1$ chosen numbers (the pigeons!). By PHP, two distinct numbers $x_i, x_j$ share the same odd part $m$. Then $x_i = 2^{e_i} m$ and $x_j = 2^{e_j} m$, so whichever has the smaller exponent divides the other! $\square$
4. **Minimum picks for a guarantee:** If a drawer holds 8 red, 10 blue, and 12 green socks (3 colors), how many draws guarantee 4 socks of the same color? Worst case distributes evenly: $3 + 3 + 3 = 9$ leaves no color at 4, so **$10$** draws suffice (check: $\lceil 10/3 \rceil = 4$).

## 5.6 Linear Homogeneous Recurrences (Characteristic Equation)

A **2nd-order linear homogeneous recurrence with constant coefficients** has the form:
$$a_n = c_1 a_{n-1} + c_2 a_{n-2} \quad (n \ge 2),$$
with initial conditions $a_0, a_1$. Guessing $a_n = r^n$ ($r \ne 0$) and dividing by $r^{n-2}$ gives the **characteristic equation**:
$$r^2 - c_1 r - c_2 = 0.$$

### Case A: Distinct Roots $r_1 \ne r_2$
General solution: $a_n = A r_1^n + B r_2^n$. Solve for constants $A, B$ from $a_0, a_1$.

**Worked Example 5.2 (Clean Integer Roots):**
Solve $a_n = 5a_{n-1} - 6a_{n-2}$ for $n \ge 2$, with $a_0 = 2, a_1 = 5$.
- Characteristic equation: $r^2 - 5r + 6 = 0 \implies (r - 2)(r - 3) = 0 \implies r_1 = 2, r_2 = 3$.
- General form: $a_n = A \cdot 2^n + B \cdot 3^n$.
- Plug initial conditions:
  - $n = 0$: $A + B = 2$.
  - $n = 1$: $2A + 3B = 5$.
- Subtract $2(A + B = 2)$ from the second equation: $B = 1$, hence $A = 1$.
- **Closed form:** $a_n = 2^n + 3^n$.
  - Sanity check: $a_2 = 5(5) - 6(2) = 13$, and $2^2 + 3^2 = 4 + 9 = 13$! Matches!

*(Fibonacci note: $F_n = F_{n-1} + F_{n-2}$, $F_0 = 0, F_1 = 1$ gives $r^2 - r - 1 = 0$, roots $\phi = \frac{1+\sqrt{5}}{2}$ and $\psi = \frac{1-\sqrt{5}}{2}$, yielding Binet's formula $F_n = \frac{\phi^n - \psi^n}{\sqrt{5}}$.)*

### Case B: Repeated Root $r_1 = r_2 = r$
General solution (DMOI3 Section 2.4): $a_n = A r^n + B n r^n = (A + Bn) r^n$.

**Worked Example 5.3 (Repeated Root):**
Solve $a_n = 6a_{n-1} - 9a_{n-2}$ for $n \ge 2$, with $a_0 = 1, a_1 = 6$.
- Characteristic equation: $r^2 - 6r + 9 = 0 \implies (r - 3)^2 = 0 \implies r = 3$ (multiplicity 2).
- General form: $a_n = (A + Bn) \cdot 3^n$.
- Plug initial conditions:
  - $n = 0$: $A \cdot 1 = 1 \implies A = 1$.
  - $n = 1$: $(1 + B) \cdot 3 = 6 \implies 1 + B = 2 \implies B = 1$.
- **Closed form:** $a_n = (1 + n) \cdot 3^n$.
  - Sanity check: $a_2 = 6(6) - 9(1) = 27$, and $(1 + 2) \cdot 3^2 = 27$! Matches!

*(Brief note on non-homogeneous recurrences $a_n = c_1 a_{n-1} + c_2 a_{n-2} + g(n)$: add a particular solution $a_n^{(p)}$ matching $g(n)$'s shape to the homogeneous general solution $a_n^{(h)}$, then solve constants using initial conditions.)*

## 5.7 Master Theorem Intuition (Divide-and-Conquer Recurrences)

Algorithms splitting size $n$ into $a$ subproblems of size $n/b$ with combine cost $f(n)$ obey:
$$T(n) = a T(n / b) + f(n) \qquad (a \ge 1,\; b > 1).$$

```text
Recursion tree (depth = log_b n):
Level 0:           f(n)                 -> work = f(n)
Level 1:   f(n/b)  ...  f(n/b)  (ax)    -> work = a * f(n/b)
Level 2:  ... (a^2 subproblems) ...     -> work = a^2 * f(n/b^2)
  ...
Leaves:  a^(log_b n) = n^(log_b a) leaves -> leaf work = Theta(n^(log_b a))
```

Compare **leaf work** $n^c$ (where $c = \log_b a$) against **root work** $f(n)$:

| Case | Condition (with $\epsilon > 0$) | Winner | Result $T(n)$ |
| :-: | --- | --- | --- |
| **1 (Leaf-heavy)** | $f(n) = O(n^{c - \epsilon})$ | Leaves dominate | $\Theta(n^{\log_b a})$ |
| **2 (Balanced)** | $f(n) = \Theta(n^c \log^k n)$, $k \ge 0$ | Every level equal | $\Theta(n^{\log_b a} \log^{k+1} n)$ |
| **3 (Root-heavy)** | $f(n) = \Omega(n^{c + \epsilon})$ AND regularity $a f(n/b) \le \delta f(n)$ ($\delta < 1$) | Root dominates | $\Theta(f(n))$ |

### Worked CS Cases
1. **Binary Search:** $T(n) = T(n/2) + \Theta(1)$. Here $a=1, b=2 \implies n^{\log_2 1} = n^0 = 1$. Matches Case 2 ($k=0$): $T(n) = \Theta(\log n)$.
2. **Merge Sort:** $T(n) = 2T(n/2) + \Theta(n)$. Here $n^{\log_2 2} = n$. Matches Case 2 ($k=0$): $T(n) = \Theta(n \log n)$.
3. **Karatsuba Multiplication:** $T(n) = 3T(n/2) + \Theta(n)$. Here $n^{\log_2 3} \approx n^{1.585}$. Since $f(n) = n = O(n^{1.585 - 0.5})$, Case 1 applies: $T(n) = \Theta(n^{\log_2 3})$.
4. **Root-heavy example:** $T(n) = 2T(n/2) + n^2$. Here $n^{\log_2 2} = n$, $f(n) = n^2 = \Omega(n^{1+1})$, and regularity holds: $2(n/2)^2 = n^2/2 \le \frac{1}{2} n^2$. Case 3 gives $T(n) = \Theta(n^2)$.

*(Gap trap: $T(n) = 2T(n/2) + n / \log n$ is NOT solved by the basic Master Theorem because $1/\log n$ is not a polynomial gap $n^{-\epsilon}$!)*

## 5.8 Bridge to Probability and Statistics (PnS)

> **Cross-subject bridge:** This section links Discrete Structures counting directly to **Probability & Statistics (PnS)**.

In a finite sample space $S$ of **equally likely** outcomes, the probability of an event $E \subseteq S$ is purely a counting ratio:
$$P(E) = \frac{|E|}{|S|}.$$

- **Worked bridge example (5-card hand with exactly 2 aces):**
  - Sample space: $|S| = \binom{52}{5} = 2{,}598{,}960$.
  - Favorable hands: pick 2 of 4 aces ($\binom{4}{2} = 6$) AND 3 of the 48 non-aces ($\binom{48}{3} = 17{,}296$). By Product Rule: $|E| = 6 \times 17{,}296 = 103{,}776$.
  - Probability: $P(E) = \frac{103{,}776}{2{,}598{,}960} \approx 0.0399$ (about $3.99\%$).

When outcomes are **not** equally likely, or involve conditional probability, random variables, and expectation, continue in the **Probability & Statistics** subject track.

## 5.9 Self-Check Practice Problems

1. How many 8-bit strings contain **either** at least two leading `0`s **or** at least two trailing `1`s? *(Use PIE on 2 sets: $2^6 + 2^6 - 2^4 = 112$.)*
   - Answer: $112$. Let $A$ be strings starting with `00` ($|A| = 2^6 = 64$, 6 free bits) and $B$ be strings ending with `11` ($|B| = 2^6 = 64$). Their overlap $A \cap B$ fixes both ends (`00xxxx11`), so $|A \cap B| = 2^4 = 16$. By PIE, $|A \cup B| = 64 + 64 - 16 = 112$.
2. Prove algebraically that $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.
   - Answer: For $1 \le k \le n - 1$, expand the RHS and put over the common denominator $k!(n-k)!$: $\frac{(n-1)!}{(k-1)!(n-k)!} + \frac{(n-1)!}{k!(n-k-1)!} = \frac{k(n-1)! + (n-k)(n-1)!}{k!(n-k)!} = \frac{n(n-1)!}{k!(n-k)!} = \frac{n!}{k!(n-k)!} = \binom{n}{k}$.
3. Solve $a_n = 4a_{n-1} - 4a_{n-2}$ with $a_0 = 1, a_1 = 4$. *(Repeated root $r = 2 \implies a_n = (1 + n)2^n$.)*
   - Answer: The characteristic equation is $r^2 - 4r + 4 = (r - 2)^2 = 0$, giving repeated root $r = 2$. Thus $a_n = (A + Bn)2^n$. Plugging in $a_0 = 1$ gives $A = 1$, and $a_1 = 4$ gives $(1 + B) \cdot 2 = 4 \implies B = 1$. Closed form: $a_n = (1 + n)2^n$ (check: $a_2 = 4(4) - 4(1) = 12 = 3 \cdot 2^2$).
4. Apply the Master Theorem to Strassen's algorithm: $T(n) = 7T(n/2) + \Theta(n^2)$.
   - Answer: Here $a = 7$, $b = 2$, and $f(n) = \Theta(n^2)$, so $c = \log_2 7 \approx 2.807$. Since $f(n) = O(n^{c - \epsilon})$ for any $0 < \epsilon \le \log_2 7 - 2 \approx 0.807$, **Case 1 (leaf-heavy)** applies, giving $T(n) = \Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$.
