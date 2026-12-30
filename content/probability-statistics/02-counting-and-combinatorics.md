# Chapter 2: Counting and Combinatorics

> **Prerequisites:** Chapter 1 (classical equally likely probability $P(A) = |A|/|S|$ and complement rule).
> **Primary Alignment:** Penn State STAT 414 (Lesson 03); MIT 18.05 (Class 1, Studio 1); Blitzstein & Hwang (Chapter 1).

When a finite sample space consists of equally likely outcomes, computing probability reduces to **counting cleanly**: counting $|A|$ and $|S|$ without missing cases or double-counting them.

## 2.1 Fundamental Counting Principles

### Multiplication Principle (Product Rule)
Suppose a procedure consists of $m$ sequential stages. If stage 1 has $n_1$ choices, and for *every* outcome of stage 1 stage 2 has $n_2$ choices, and so on through $n_m$ choices for stage $m$, then the total number of complete sequences is:
$$n_1 \times n_2 \times \cdots \times n_m.$$
*Note:* The counts $n_2, \ldots, n_m$ must not depend on *which* earlier choices were made (though the available *set* of options may change, as when sampling without replacement).

### Addition Principle (Sum Rule)
If a task can be done by choosing from $k$ **mutually exclusive (disjoint)** sets of options of sizes $n_1, n_2, \ldots, n_k$, then the total number of ways is:
$$n_1 + n_2 + \cdots + n_k.$$
If the sets overlap, use **inclusion-exclusion**: $|A \cup B| = |A| + |B| - |A \cap B|$.

### Complement Counting ("At Least One")
Whenever counting an event $A$ directly splits into messy overlapping cases (especially phrases like *"at least one"*, *"not all"*), count the complement inside the full space:
$$|A| = |S| - |A^c|, \qquad P(A) = 1 - \frac{|A^c|}{|S|}.$$

### Factorials
For integer $n \ge 1$, $n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$. By convention, **$0! = 1$** because:
- There is exactly $1$ way to arrange zero objects (the empty arrangement).
- It preserves recursive and combinatorial identities such as $n! = n(n-1)!$ at $n = 1$ and $\binom{n}{n} = \frac{n!}{n!\,0!} = 1$.

### Solved Example 1: Passwords and Complement Counting
A 4-character PIN/password uses lowercase English letters (26) and digits (10), giving 36 symbols.
1. **Repetition allowed:** $36^4 = 1{,}679{,}616$ passwords.
2. **No repeated characters:** $36 \times 35 \times 34 \times 33 = 1{,}413{,}720$ passwords.
3. **At least one digit (repetition allowed):** Count the complement (all letters, no digits): $26^4 = 456{,}976$. Thus:
   $$|\text{at least one digit}| = 1{,}679{,}616 - 456{,}976 = 1{,}222{,}640.$$
   For a uniformly random password, $P(\text{at least one digit}) = \frac{1{,}222{,}640}{1{,}679{,}616} \approx 0.7279$ (72.8%).

## 2.2 Permutations (Order Matters)

A **permutation** is an *ordered* arrangement of objects.

1. **All $n$ distinct objects in a line:**
   $$n! = n(n-1)\cdots 1.$$
2. **$k$-permutations (choosing and ordering $k$ out of $n$ distinct objects, without replacement):**
   $$P(n, k) = \frac{n!}{(n - k)!} = n(n-1)\cdots(n-k+1), \qquad 0 \le k \le n.$$
   *Intuition:* Fill $k$ distinct slots one by one using the multiplication principle.
3. **Permutations with repeated (indistinguishable) objects (Multinomial coefficient):**
   Given $n$ total objects made of $r$ distinct types with counts $n_1, n_2, \ldots, n_r$ satisfying $n_1 + n_2 + \cdots + n_r = n$, the number of distinguishable linear arrangements is:
   $$\binom{n}{n_1, n_2, \ldots, n_r} = \frac{n!}{n_1!\,n_2!\cdots n_r!}.$$
   *Proof:* Temporarily label all $n$ objects distinct, giving $n!$ arrangements. Each distinguishable arrangement is overcounted because identical items of type $j$ can be permuted among themselves in $n_j!$ ways without changing the visible pattern. Dividing out $\prod_{j=1}^r n_j!$ removes the overcount. $\square$
4. **Circular permutations:** Arranging $n$ distinct people around a circular table where only relative seating (rotations considered identical) matters:
   $$(n - 1)!$$
   *Proof:* Fix one person's seat to break rotational symmetry; the remaining $n - 1$ people can be ordered in $(n - 1)!$ ways. (If reflections are *also* considered identical, as on a rotatable key ring or necklace with $n \ge 3$ beads, divide by 2 to get $\frac{(n-1)!}{2}$.)

### Solved Example 2: Distinct Permutations of `STATISTICS`
The word `STATISTICS` has $n = 10$ letters: 3 `S`, 3 `T`, 2 `I`, 1 `A`, 1 `C` ($3+3+2+1+1=10$).
$$\frac{10!}{3!\,3!\,2!\,1!\,1!} = \frac{3{,}628{,}800}{6 \times 6 \times 2 \times 1 \times 1} = \frac{3{,}628{,}800}{72} = 50{,}400.$$

### Solved Example 3: Circular Seating with an Adjacency Constraint
In how many ways can 8 people sit around a round table (rotations identical)? What if 2 specific people (Alice and Bob) must sit next to each other?
1. **Unrestricted:** $(8 - 1)! = 7! = 5{,}040$.
2. **Alice and Bob together:** Glue `{Alice, Bob}` into a single super-unit. Now arrange $7$ units around a circle in $(7 - 1)! = 6! = 720$ ways. Inside the super-unit, Alice and Bob can sit in $2! = 2$ orders (AB or BA). Total: $720 \times 2 = 1{,}440$ ways.

## 2.3 Combinations and Binomial Identities (Order Does Not Matter)

A **combination** is an *unordered* subset of size $k$ drawn from $n$ distinct objects without replacement, written $\binom{n}{k}$ (read "$n$ choose $k$"), or $C(n, k)$.

$$\binom{n}{k} = \frac{P(n, k)}{k!} = \frac{n!}{k!\,(n - k)!}, \qquad 0 \le k \le n.$$
(By convention, $\binom{n}{k} = 0$ if $k < 0$ or $k > n$.)

*Derivation:* Every unordered subset of size $k$ produces $k!$ distinct ordered $k$-permutations. Hence $k! \binom{n}{k} = P(n, k) = \frac{n!}{(n-k)!}$.

### Key Identities (with Combinatorial Proofs)

1. **Symmetry:** $\binom{n}{k} = \binom{n}{n - k}$.
   *Proof:* Choosing $k$ elements to *include* uniquely determines the $n - k$ elements to *exclude*.
2. **Pascal's Identity:** For $1 \le k \le n$:
   $$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}.$$
   *Combinatorial proof:* Fix one special element $x$ among $n$ items. A $k$-subset either **contains $x$** (choose the other $k-1$ from $n-1$ in $\binom{n-1}{k-1}$ ways) or **excludes $x$** (choose all $k$ from $n-1$ in $\binom{n-1}{k}$ ways). These cases are disjoint and exhaustive.
3. **Vandermonde's Identity:** For $0 \le k \le m + n$:
   $$\binom{m + n}{k} = \sum_{j=0}^{k} \binom{m}{j}\binom{n}{k - j}.$$
   *Combinatorial proof:* Choose $k$ people from $m$ engineers and $n$ mathematicians by conditioning on the number $j$ of engineers chosen.

### The Binomial Theorem

For any real (or complex) numbers $x, y$ and non-negative integer $n$:
$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}.$$
*Combinatorial proof:* Expanding $(x+y)(x+y)\cdots(x+y)$ produces $2^n$ products obtained by picking either $x$ or $y$ from each of the $n$ parentheses. A term equals $x^k y^{n-k}$ precisely when $x$ is picked from $k$ factors and $y$ from the remaining $n - k$. There are $\binom{n}{k}$ such subsets. $\square$

**Immediate corollaries:**
- Set $x = 1, y = 1$: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$ (total number of subsets of an $n$-element set).
- Set $x = -1, y = 1$ (for $n \ge 1$): $\sum_{k=0}^{n} (-1)^k \binom{n}{k} = 0$ (even-sized subsets equal odd-sized subsets).

### Solved Example 4: Committee Selection with a Constraint
A committee of 4 is chosen uniformly at random from 5 engineers and 4 mathematicians (9 people total). Find the probability that it contains **at least 2 mathematicians**.

Total committees: $|S| = \binom{9}{4} = 126$. Split favorable outcomes into disjoint cases:
- Exactly 2 mathematicians, 2 engineers: $\binom{4}{2}\binom{5}{2} = 6 \times 10 = 60$.
- Exactly 3 mathematicians, 1 engineer: $\binom{4}{3}\binom{5}{1} = 4 \times 5 = 20$.
- Exactly 4 mathematicians, 0 engineers: $\binom{4}{4}\binom{5}{0} = 1 \times 1 = 1$.

Total favorable: $60 + 20 + 1 = 81$. Therefore:
$$P(\text{at least 2 mathematicians}) = \frac{81}{126} = \frac{9}{14} \approx 0.6429.$$

## 2.4 Stars and Bars (Combinations with Repetition)

Suppose we distribute $n$ **identical (indistinguishable)** objects into $k$ **distinct (labeled)** bins. Equivalently, we count integer solutions to:
$$x_1 + x_2 + \cdots + x_k = n.$$

1. **Non-negative integer solutions ($x_i \ge 0$, empty bins allowed):**
   $$\binom{n + k - 1}{k - 1} = \binom{n + k - 1}{n}.$$
   *Bijection proof:* Represent the $n$ items as $n$ stars (`*`) and separate the $k$ bins using $k - 1$ bars (`|`). Any sequence of $n$ stars and $k - 1$ bars uniquely specifies how many items go into each bin (stars between bars; adjacent bars mean an empty bin). There are $n + k - 1$ total slots, and choosing which $k - 1$ hold bars gives $\binom{n+k-1}{k-1}$. $\square$

2. **Positive integer solutions ($x_i \ge 1$, every bin gets at least 1, $n \ge k$):**
   $$\binom{n - 1}{k - 1}.$$
   *Proof:* Place 1 item into each bin first, leaving $n - k \ge 0$ items to distribute freely (non-negatively). Substitute $n' = n - k$ into the first formula: $\binom{(n-k)+k-1}{k-1} = \binom{n-1}{k-1}$. $\square$

### Solved Example 5: Load Balancing Identical Compute Jobs
A cluster has 4 distinct servers, and 10 identical batch jobs arrive.
1. **Servers may remain idle ($x_i \ge 0$):** $\binom{10 + 4 - 1}{4 - 1} = \binom{13}{3} = \frac{13 \times 12 \times 11}{6} = 286$ allocations.
2. **Every server must receive at least 1 job ($x_i \ge 1$):** $\binom{10 - 1}{4 - 1} = \binom{9}{3} = \frac{9 \times 8 \times 7}{6} = 84$ allocations.

*(Subtle CS note: These count distinguishable **allocation vectors** $(x_1, x_2, x_3, x_4)$. In probability, if each job independently chooses a server uniformly at random, the allocation vectors are NOT equally likely; the $4^{10}$ labeled sequences are!)*

## 2.5 Sampling Summary Table and Decision Guide

Choosing $k$ objects from a pool of $n$ distinct objects:

| | **Order Matters** (sequence / tuple) | **Order Does Not Matter** (subset / multiset) |
| :--- | :--- | :--- |
| **With Replacement** (repeats allowed) | $n^k$ | $\binom{n + k - 1}{k}$ (Stars & Bars) |
| **Without Replacement** (no repeats) | $P(n, k) = \frac{n!}{(n - k)!}$ | $\binom{n}{k} = \frac{n!}{k!\,(n - k)!}$ |

*Watch the variable role in the bottom-right vs top-right:* In the top-right cell, we pick $k$ items *with repetition* from $n$ *distinct types*, so $k$ acts as the number of stars and $n$ as the number of bins.

### Quick Decision Flowchart
1. **Are you counting ordered tuples or unordered sets?** If swapping two chosen items creates a different outcome, order matters.
2. **Are repeats allowed?** Yes $\to$ with replacement; No $\to$ without replacement.
3. **Are the objects to be arranged partially identical?** Yes $\to$ multinomial $\frac{n!}{n_1!\cdots n_r!}$.
4. **Is it easier to count the complement?** Check for phrases like *"at least one"*.
5. **For probability ratios:** Verify that the numerator and denominator use the **same** counting convention (both ordered, or both unordered) and that outcomes in $|S|$ are truly equally likely!

## 2.6 Classic Counting-Based Probability Problems

### Solved Example 6: Poker Hands (Full House and Flush)
A standard 52-card deck has 13 ranks and 4 suits. A 5-card hand is dealt uniformly without replacement:
$$|S| = \binom{52}{5} = 2{,}598{,}960.$$

1. **Full House** (3 cards of one rank + 2 cards of a different rank):
   - Choose the triple's rank: $13$ ways.
   - Choose 3 of its 4 suits: $\binom{4}{3} = 4$ ways.
   - Choose the pair's *different* rank: $12$ ways (NOT $\binom{13}{2}$, because triple and pair play different roles!).
   - Choose 2 of its 4 suits: $\binom{4}{2} = 6$ ways.
   - Count: $13 \times 4 \times 12 \times 6 = 3{,}744$.
   - Probability: $\frac{3{,}744}{2{,}598{,}960} = \frac{6}{4165} \approx 0.001441$ (about 1 in 694 hands).

2. **Flush** (all 5 cards of the same suit):
   - Choose the suit: $4$ ways.
   - Choose 5 of its 13 ranks: $\binom{13}{5} = 1{,}287$ ways.
   - Including straight flushes (and royal flushes): $4 \times 1{,}287 = 5{,}148$, giving $P = \frac{5{,}148}{2{,}598{,}960} \approx 0.001981$.
   - Excluding the $4 \times 10 = 40$ straight flushes (Ace-low through Ace-high in each suit): $5{,}148 - 40 = 5{,}108$, giving $P = \frac{5{,}108}{2{,}598{,}960} \approx 0.001965$.

### Solved Example 7: The Birthday Paradox
Ignore leap years (365 equally likely birthdays) and assume $n$ people have independent birthdays. Find the probability that **at least two people share a birthday**.

Direct counting of matches is messy (pairs, triples, multiple pairs). Use complement counting:
$$P(\text{all } n \text{ distinct}) = \frac{P(365, n)}{365^n} = \frac{365}{365} \cdot \frac{364}{365} \cdots \frac{365 - n + 1}{365} = \prod_{j=0}^{n-1}\left(1 - \frac{j}{365}\right).$$
Therefore $P(\text{at least one match}) = 1 - \frac{P(365, n)}{365^n}$.

**Useful exponential approximation:** Using $1 - x \approx e^{-x}$ for small $x$:
$$P(\text{all distinct}) \approx \exp\left(-\sum_{j=0}^{n-1} \frac{j}{365}\right) = \exp\left(-\frac{n(n-1)}{730}\right) \implies P(\text{match}) \approx 1 - e^{-n(n-1)/730}.$$

| Group size $n$ | Exact $P(\text{all distinct})$ | Exact $P(\text{match})$ | Exponential approx |
| :---: | :---: | :---: | :---: |
| 10 | 0.8831 | 0.1169 | 0.1160 |
| 22 | 0.5243 | 0.4757 | 0.4689 |
| **23** | **0.4927** | **0.5073** | **0.5000** |
| 30 | 0.2937 | 0.7063 | 0.6963 |
| 50 | 0.0296 | 0.9704 | 0.9651 |
| 70 | 0.00084 | 0.9992 | 0.9987 |

With just **23 people**, there are $\binom{23}{2} = 253$ distinct *pairs* of people, pushing the match probability past 50%!

### Solved Example 8: Hash Table Collision Preview (CS Application)
The birthday paradox governs hash collisions directly: hashing $k$ keys uniformly into $m$ buckets has collision probability
$$P(\text{at least one collision}) = 1 - \frac{P(m, k)}{m^k} \approx 1 - e^{-k(k-1)/(2m)}.$$
For $k = 10$ keys and $m = 100$ buckets:
- Exact: $P(\text{no collision}) = \frac{P(100, 10)}{100^{10}} \approx 0.6282 \implies P(\text{collision}) \approx 0.3718$ (37.2%).
- Exponential approximation: $1 - e^{-90/200} = 1 - e^{-0.45} \approx 0.3624$ (36.2%).
In general, collisions reach 50% around $k \approx \sqrt{2m \ln 2} \approx 1.18\sqrt{m}$ (the birthday bound in cryptography).

### Solved Example 9: Sampling With vs. Without Replacement
An urn contains 5 red and 7 blue marbles (12 total). Draw 3 marbles. Find $P(\text{exactly 2 red})$.
1. **With replacement:** Choose which 2 of the 3 draws are red in $\binom{3}{2} = 3$ ways; each such ordered sequence has $5^2 \cdot 7$ choices out of $12^3$:
   $$P = \frac{\binom{3}{2} \cdot 5^2 \cdot 7}{12^3} = \frac{525}{1728} = \frac{175}{576} \approx 0.3038.$$
   (This is the Binomial distribution, Chapter 4.)
2. **Without replacement:** Unordered subsets of size 3:
   $$P = \frac{\binom{5}{2}\binom{7}{1}}{\binom{12}{3}} = \frac{10 \times 7}{220} = \frac{70}{220} = \frac{7}{22} \approx 0.3182.$$
   (This is the Hypergeometric distribution, Chapter 4.)

## 2.7 Common Mistakes & Pitfalls

1. **Overcounting by choosing sequentially without dividing out symmetry:** Picking two cards of the same rank as $13 \times 4 \times 3$ counts `A-spade, A-heart` and `A-heart, A-spade` separately; divide by $2!$ if unordered.
2. **Mixing ordered numerator with unordered denominator:** Keep both $|A|$ and $|S|$ consistently ordered or consistently unordered.
3. **Treating indistinguishable stars-and-bars configurations as equally likely in probability:** Only labeled trajectories ($k^n$) are equally likely when items are dropped independently.
4. **Confusing "no match with *me*" vs "any two people match":** With 23 people, matching *your* birthday has probability $1 - (364/365)^{22} \approx 0.0586$, far below $0.5073$!

## 2.8 Quick Self-Check Questions

1. How many distinct arrangements exist for the letters in `MISSISSIPPI` (11 letters: 1 M, 4 I, 4 S, 2 P)?
   - *Answer:* $\frac{11!}{1!\,4!\,4!\,2!} = \frac{39{,}916{,}800}{1{,}152} = 34{,}650$.
2. How many ways can you distribute 6 identical stickers to 3 children if every child gets at least 1?
   - *Answer:* $\binom{6-1}{3-1} = \binom{5}{2} = 10$.
3. Why does $\binom{n}{k} = \frac{P(n,k)}{k!}$ divide by $k!$?
   - *Answer:* Each unordered $k$-subset corresponds to $k!$ distinct orderings in $P(n,k)$.
