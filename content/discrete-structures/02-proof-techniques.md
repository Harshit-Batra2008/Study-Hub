# Chapter 2: Proof Techniques

> **Course alignment:** Standard university CS Discrete Structures (verified against DMOI3 Sections 2.5 and 3.2, and MIT 6.042J Lectures 1-3 / Chapters 2-3 outline).

## 2.1 Anatomy of a Proof and Core Definitions

A **mathematical proof** is a finite, logically valid sequence of statements starting from axioms, definitions, and previously proved theorems, ending at the target claim. Unlike testing 1,000 inputs in code, a proof establishes truth for **every** case in the domain.

Standard definitions used throughout this chapter (for integers $a, b, n \in \mathbb{Z}$):
- **Even**: $n$ is even iff $\exists k \in \mathbb{Z}$ such that $n = 2k$.
- **Odd**: $n$ is odd iff $\exists k \in \mathbb{Z}$ such that $n = 2k + 1$.
- **Divides** ($a \mid b$, read "$a$ divides $b$"): for $a \ne 0$, $\exists k \in \mathbb{Z}$ such that $b = ak$.
- **Prime**: an integer $p \ge 2$ whose only positive divisors are $1$ and $p$.
- **Composite**: an integer $n \ge 2$ that is not prime (so $n = ab$ for integers $2 \le a, b < n$).
- **Rational**: $r \in \mathbb{Q}$ iff $\exists p, q \in \mathbb{Z}$ with $q \ne 0$ and $r = \frac{p}{q}$. (We may further choose $\gcd(p, q) = 1$, i.e., lowest terms.)

## 2.2 Direct Proof

To prove $\forall x\, (P(x) \to Q(x))$ directly:
1. Introduce an arbitrary element $x$ and **assume $P(x)$** holds.
2. Unfold definitions and apply algebra/logic.
3. Deduce $Q(x)$ and close with a concluding sentence.

### Worked Proof 2.1: Sum of Two Odd Integers Is Even
**Claim:** For all integers $m, n$, if $m$ and $n$ are odd, then $m + n$ is even.

**Proof:** Let $m, n \in \mathbb{Z}$ be arbitrary odd integers. By definition, there exist $j, k \in \mathbb{Z}$ such that $m = 2j + 1$ and $n = 2k + 1$. Adding them:
$$m + n = (2j + 1) + (2k + 1) = 2j + 2k + 2 = 2(j + k + 1).$$
Since $j, k \in \mathbb{Z}$, $t = j + k + 1 \in \mathbb{Z}$. Thus $m + n = 2t$, so $m + n$ is even. $\square$

*(Avoid reusing the same dummy variable $k$ for both $m$ and $n$! Writing $m = 2k+1$ and $n = 2k+1$ accidentally proves only $m + m$.)*

### Worked Proof 2.2: Transitivity of Divisibility
**Claim:** For integers $a, b, c$ with $a \ne 0, b \ne 0$, if $a \mid b$ and $b \mid c$, then $a \mid c$.

**Proof:** Assume $a \mid b$ and $b \mid c$. Then $b = ak$ and $c = bm$ for some $k, m \in \mathbb{Z}$. Substituting gives $c = (ak)m = a(km)$. Since $km \in \mathbb{Z}$, $a \mid c$. $\square$

## 2.3 Proof by Contrapositive

Because $P \to Q \equiv \neg Q \to \neg P$ (Chapter 1), you may prove $\forall x\, (P(x) \to Q(x))$ by assuming $\neg Q(x)$ and directly deriving $\neg P(x)$. Choose contrapositive when $\neg Q$ gives simpler algebraic structure (for example, turning "$n$ is even" into "$n$ is odd" instead of factoring $n^2$).

### Worked Proof 2.3: If $n^2$ Is Even, Then $n$ Is Even
**Claim:** For all $n \in \mathbb{Z}$, if $n^2$ is even, then $n$ is even.

**Proof (by contrapositive):** We prove the contrapositive: if $n$ is odd, then $n^2$ is odd.
Assume $n \in \mathbb{Z}$ is odd, so $n = 2k + 1$ for some $k \in \mathbb{Z}$. Then:
$$n^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1.$$
Since $2k^2 + 2k \in \mathbb{Z}$, $n^2$ is odd. Having established the contrapositive, the original claim holds. $\square$

*(Combine this with a short direct proof of the converse to prove the biconditional: $n^2$ is even $\iff n$ is even.)*

### Worked Proof 2.4: If $xy$ Is Even, Then $x$ Is Even or $y$ Is Even
**Claim:** For all $x, y \in \mathbb{Z}$, if $xy$ is even, then $x$ is even or $y$ is even.

**Proof (by contrapositive):** By De Morgan's Law, $\neg(x \text{ even} \lor y \text{ even}) \equiv (x \text{ odd} \land y \text{ odd})$.
Assume $x = 2j + 1$ and $y = 2k + 1$ for $j, k \in \mathbb{Z}$. Then:
$$xy = (2j + 1)(2k + 1) = 4jk + 2j + 2k + 1 = 2(2jk + j + k) + 1,$$
which is odd. Thus $xy$ is not even. $\square$

## 2.4 Proof by Contradiction

To prove statement $S$ by contradiction (*reductio ad absurdum*):
1. Assume $\neg S$ for the sake of contradiction.
2. Deduce an impossible statement $C \land \neg C$ (e.g., $1 = 0$, or an integer is both even and odd, or a fraction in lowest terms shares factor $2$).
3. Conclude $\neg S$ is false, so $S$ must be true.

### Worked Proof 2.5: $\sqrt{2}$ Is Irrational
**Claim:** $\sqrt{2} \notin \mathbb{Q}$.

**Proof (by contradiction):** Suppose $\sqrt{2}$ were rational. Then $\sqrt{2} = \frac{p}{q}$ for some integers $p, q$ with $q \ne 0$, chosen in **lowest terms** so that $\gcd(p, q) = 1$ (no common prime factor).

Squaring both sides and multiplying by $q^2$:
$$2 = \frac{p^2}{q^2} \implies p^2 = 2q^2.$$
Thus $p^2$ is even. By Worked Proof 2.3, $p$ must be even, so $p = 2k$ for some $k \in \mathbb{Z}$. Substituting back:
$$(2k)^2 = 2q^2 \implies 4k^2 = 2q^2 \implies q^2 = 2k^2.$$
Hence $q^2$ is even, so by Worked Proof 2.3 again, $q$ is even.

Therefore both $p$ and $q$ are divisible by $2$, contradicting $\gcd(p, q) = 1$. Hence $\sqrt{2}$ is irrational. $\square$

### Worked Proof 2.6: Infinitely Many Primes (Euclid's Theorem)
**Claim:** There are infinitely many prime numbers.

**Proof (by contradiction):** Assume there are only finitely many primes, and list them all as $p_1, p_2, \dots, p_k$ (note $k \ge 1$ since $2$ is prime). Construct the integer:
$$N = p_1 p_2 \cdots p_k + 1.$$
Since each $p_i \ge 2$, we have $N \ge 3 > 1$. Every integer greater than $1$ has at least one prime divisor (proved below in Worked Proof 2.11). Let $q$ be a prime divisor of $N$.

Because our list contains *every* prime, $q = p_j$ for some $1 \le j \le k$. Thus $q$ divides the product $p_1 p_2 \cdots p_k$, and $q$ also divides $N$. Therefore $q$ must divide their difference:
$$q \mid (N - p_1 p_2 \cdots p_k) \implies q \mid 1.$$
This is impossible because every prime satisfies $q \ge 2$, and no integer $\ge 2$ divides $1$. Contradiction! Therefore infinitely many primes exist. $\square$

*(Common misconception: This proof does **not** claim $N = p_1 p_2 \cdots p_k + 1$ is itself always prime! For example, $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031 = 59 \times 509$, which is composite. What matters is that its prime factors cannot appear in $\{p_1, \dots, p_k\}$.)*

## 2.5 Proof by Cases (Exhaustion)

Split the domain into mutually exhaustive cases $C_1 \lor C_2 \lor \dots \lor C_m$, and prove $C_i \to Q$ for every case.

### Worked Proof 2.7: $n^2 + n$ Is Always Even
**Claim:** For all $n \in \mathbb{Z}$, $n^2 + n$ is even.

**Proof:** Factor $n^2 + n = n(n + 1)$. Every integer is either even or odd (by the Division Algorithm mod $2$):
- **Case 1 ($n$ is even):** Write $n = 2k$. Then $n(n + 1) = 2k(2k + 1) = 2(k(2k + 1))$, which is even.
- **Case 2 ($n$ is odd):** Write $n = 2k + 1$. Then $n + 1 = 2k + 2 = 2(k + 1)$, so $n(n + 1) = 2(2k + 1)(k + 1)$, which is even.

In every case $n^2 + n$ is even. $\square$

### Worked Proof 2.8: $n^3 - n$ Is Divisible by $3$
Using cases on remainder mod $3$ ($n = 3q$, $3q+1$, or $3q+2$), notice $n^3 - n = (n-1)n(n+1)$:
- $n = 3q$: factor $n$ is a multiple of $3$.
- $n = 3q + 1$: factor $n - 1 = 3q$ is a multiple of $3$.
- $n = 3q + 2$: factor $n + 1 = 3q + 3 = 3(q + 1)$ is a multiple of $3$.
Hence $3 \mid (n^3 - n)$ for all $n \in \mathbb{Z}$. $\square$

## 2.6 Disproof by Counterexample

To disprove a universal statement $\forall x \in D,\, P(x)$, negate it: $\exists x \in D,\, \neg P(x)$. You only need **one** concrete value $c \in D$ making $P(c)$ false.
- **Claim (false):** "For all $n \in \mathbb{N}$, $n^2 + n + 41$ is prime."
  - **Disproof:** Test $n = 41$. Then $41^2 + 41 + 41 = 41(41 + 1 + 1) = 41 \cdot 43$, which is composite. (In fact, $n = 40$ also fails: $40^2 + 40 + 41 = 41^2$.)
- **Claim (false):** "For all integers $a, b, c$ with $a \ne 0$, if $a \mid bc$, then $a \mid b$ or $a \mid c$."
  - **Disproof:** Let $a = 6, b = 2, c = 3$. Then $6 \mid (2 \cdot 3) = 6$, yet $6 \nmid 2$ and $6 \nmid 3$. *(This holds only when $a$ is prime: Euclid's Lemma.)*

## 2.7 Mathematical Induction (Weak Induction)

Induction proves $\forall n \ge n_0,\, P(n)$ like falling dominoes:
```
[P(n0)] ---> [P(n0+1)] ---> [P(n0+2)] ---> ... ---> [P(k)] ---> [P(k+1)] ---> ...
 Base case     Step 1         Step 2                 IH implies next domino falls
```

**Template:**
1. **State predicate** $P(n)$ and starting integer $n_0$.
2. **Base case:** Prove $P(n_0)$ directly.
3. **Inductive step:** Fix an arbitrary integer $k \ge n_0$. Assume the **Inductive Hypothesis (IH)** $P(k)$ is true. Deduce $P(k + 1)$.
4. **Conclusion:** By the Principle of Mathematical Induction, $P(n)$ holds for all integers $n \ge n_0$.

### Worked Proof 2.9: Sum of First $n$ Positive Integers
**Claim:** For all integers $n \ge 1$, $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$.

**Proof:** Let $P(n)$ be the identity above.
- **Base case ($n = 1$):** LHS $= 1$; RHS $= \frac{1(1+1)}{2} = 1$. So $P(1)$ holds.
- **Inductive step:** Fix $k \ge 1$ and assume $P(k)$: $\sum_{i=1}^{k} i = \frac{k(k+1)}{2}$. Then:
  $$\sum_{i=1}^{k+1} i = \left(\sum_{i=1}^{k} i\right) + (k + 1) \stackrel{\text{IH}}{=} \frac{k(k+1)}{2} + (k + 1) = (k + 1)\left(\frac{k}{2} + 1\right) = \frac{(k+1)(k+2)}{2}.$$
  This matches $P(k+1)$. By induction, $P(n)$ holds for all $n \ge 1$. $\square$

### Worked Proof 2.10: Inequality $2^n > n^2$ for $n \ge 5$
Notice $2^4 = 16 = 4^2$ fails at $n = 4$! Induction need not start at $0$ or $1$.
- **Base case ($n = 5$):** $2^5 = 32 > 25 = 5^2$. Holds.
- **Inductive step:** Fix $k \ge 5$ and assume $2^k > k^2$. We want $2^{k+1} > (k+1)^2 = k^2 + 2k + 1$:
  $$2^{k+1} = 2 \cdot 2^k \stackrel{\text{IH}}{>} 2k^2 = k^2 + k^2.$$
  Since $k \ge 5$, we have $k^2 \ge 5k = 2k + 3k > 2k + 1$ (as $3k \ge 15 > 1$). Thus:
  $$2^{k+1} > k^2 + 2k + 1 = (k + 1)^2.$$
  By induction, $2^n > n^2$ for all $n \ge 5$. $\square$

## 2.8 Strong Induction and the Well-Ordering Principle

In **strong (complete) induction**, the inductive hypothesis assumes **all** previous cases $P(n_0), P(n_0+1), \dots, P(k)$ to prove $P(k+1)$. Use it whenever $k + 1$ breaks into pieces smaller than $k$ (not just $k$ itself), as in recursion, trees, and number factorization.

### Worked Proof 2.11: Fundamental Theorem of Arithmetic (Existence)
**Claim:** Every integer $n \ge 2$ can be written as a product of one or more primes.

**Proof (by strong induction):**
- **Base case ($n = 2$):** $2$ is prime, so it is a product of one prime. Holds.
- **Inductive step:** Fix $k \ge 2$ and assume every integer $m$ with $2 \le m \le k$ is a product of primes. Consider $k + 1$:
  - **Case 1 ($k + 1$ is prime):** Done (a product of one prime).
  - **Case 2 ($k + 1$ is composite):** Then $k + 1 = a \cdot b$ for integers $a, b$ satisfying $2 \le a \le k$ and $2 \le b \le k$. By the strong IH, both $a$ and $b$ are products of primes. Multiplying their factorizations writes $k + 1 = ab$ as a product of primes.

By strong induction, every integer $n \ge 2$ factors into primes. $\square$
*(Uniqueness of factorization up to ordering is proved separately using Euclid's Lemma.)*

### Worked Proof 2.12: The Postage Stamp Problem (4-cent and 5-cent)
**Claim:** Every postage amount $n \ge 12$ cents can be formed using only 4-cent and 5-cent stamps.

*(Note: DMOI3 Section 2.5 works the parallel 5-cent and 8-cent stamp problem, whose threshold is $n \ge 28$ cents with 5 base cases $28, 29, 30, 31, 32$.)*

**Proof (by strong induction):**
- **Base cases ($n = 12, 13, 14, 15$):**
  - $12 = 4 + 4 + 4$ (three 4-cent)
  - $13 = 4 + 4 + 5$
  - $14 = 4 + 5 + 5$
  - $15 = 5 + 5 + 5$
- **Inductive step:** Fix $k \ge 15$ and assume $P(m)$ holds for all $12 \le m \le k$. Consider $k + 1 \ge 16$. Then $m = (k + 1) - 4 = k - 3$ satisfies $12 \le m \le k$. By the strong IH, $k - 3$ cents can be formed with 4-cent and 5-cent stamps. Add one 4-cent stamp to obtain $k + 1$ cents.

By strong induction, $P(n)$ holds for all $n \ge 12$. $\square$

*(Why are four base cases required? Because the inductive step jumps back by $4$: $k + 1 = 16$ uses $12$, $17$ uses $13$, $18$ uses $14$, and $19$ uses $15$. Missing any one of the four leaves its entire residue class mod $4$ unproved!)*

### Well-Ordering Principle (WOP) Intuition
The **Well-Ordering Principle** states: **Every nonempty subset of $\mathbb{N} = \{0, 1, 2, \dots\}$ has a least element.**

*(Fails on $\mathbb{Z}$ because $\{-1, -2, -3, \dots\}$ has no least element, and fails on $(0, 1) \subset \mathbb{R}$.)*

On $\mathbb{N}$, WOP, weak induction, and strong induction are **logically equivalent**. To prove $\forall n \in \mathbb{N}\, P(n)$ via WOP (minimal counterexample method):
1. Suppose the set of counterexamples $C = \{n \in \mathbb{N} : \neg P(n)\}$ is nonempty.
2. By WOP, $C$ has a smallest element $m$.
3. Show $m$ cannot be a base case, and use $P(m - 1)$ (or smaller $P(j)$) to prove $P(m)$, contradiction!

Example (Division Algorithm existence intuition): For $a \in \mathbb{Z}, b > 0$, let $S = \{a - qb : q \in \mathbb{Z} \text{ and } a - qb \ge 0\}$. Then $S \subseteq \mathbb{N}$ is nonempty, so by WOP it has a least element $r = a - qb \ge 0$. If $r \ge b$, then $r - b = a - (q+1)b \in S$ would be strictly smaller, contradicting minimality; hence $0 \le r < b$.

## 2.9 Common Induction Fallacies

### Fallacy 1: "All Horses Are the Same Color"
**Fake claim:** For every $n \ge 1$, any set of $n$ horses has all horses the same color.
- **Fake base case ($n = 1$):** One horse has the same color as itself. (True!)
- **Fake step:** Assume any $k$ horses share one color. Take $k + 1$ horses $\{h_1, \dots, h_{k+1}\}$.
  - Group A = $\{h_1, \dots, h_k\}$ has $k$ horses, so by IH all share a color.
  - Group B = $\{h_2, \dots, h_{k+1}\}$ has $k$ horses, so by IH all share a color.
  - Since both groups contain the overlapping horse $h_2$, all $k + 1$ horses share $h_2$'s color!
- **Where is the bug?** Look at $k = 1 \to k + 1 = 2$:
  - Group A = $\{h_1\}$, Group B = $\{h_2\}$.
  - Their intersection $A \cap B = \emptyset$! There is **no overlapping horse** to bridge the colors!
  - The step works for every $k \ge 2$, yet fails precisely at the link $1 \to 2$. One broken domino stops the entire chain.

### Fallacy 2: Missing the Base Case
**Fake claim:** $n = n + 1$ for all $n \ge 1$.
- **Fake step:** If $k = k + 1$, adding $1$ to both sides gives $k + 1 = k + 2$. (Logically valid implication!)
- **Bug:** No base case exists! Without a true $P(n_0)$, the implication $P(k) \to P(k+1)$ is vacuously true while $P(n)$ is false for every $n$.

### Fallacy 3: Assuming $P(k + 1)$ ("Circular Induction")
Never write $P(k+1)$ on line 1 and simplify both sides to an identity unless every single step is explicitly reversible (`iff`). Best practice: start from LHS of $P(k+1)$ and transform forward until you reach RHS.

## 2.10 Self-Check Practice Problems

1. Prove directly that if $n$ is odd, then $n^2 \equiv 1 \pmod{8}$. *(Hint: $n = 2k + 1 \implies n^2 - 1 = 4k(k+1)$, and $k(k+1)$ is always even.)*
   - Answer: Let $n = 2k + 1$ for some $k \in \mathbb{Z}$. Then $n^2 - 1 = (2k + 1)^2 - 1 = 4k^2 + 4k = 4k(k + 1)$. Since $k$ and $k + 1$ are consecutive integers, one of them is even, so $k(k + 1) = 2m$ for some $m \in \mathbb{Z}$. Thus $n^2 - 1 = 8m$, i.e., $8 \mid (n^2 - 1)$, so $n^2 \equiv 1 \pmod{8}$.
2. Prove by contradiction that $\sqrt{3}$ is irrational (you will need: if $3 \mid p^2$, then $3 \mid p$, proved via contrapositive mod $3$).
   - Answer: First prove the lemma by contrapositive: if $3 \nmid p$, then $p = 3k + 1$ gives $p^2 = 3(3k^2 + 2k) + 1$ and $p = 3k + 2$ gives $p^2 = 3(3k^2 + 4k + 1) + 1$, so $3 \nmid p^2$. Now suppose for contradiction that $\sqrt{3} = p/q$ with $p, q \in \mathbb{Z}$, $q \ne 0$, and $\gcd(p, q) = 1$. Squaring gives $p^2 = 3q^2$, so $3 \mid p^2$ and hence $3 \mid p$ by the lemma. Writing $p = 3m$ gives $9m^2 = 3q^2 \implies q^2 = 3m^2$, so $3 \mid q^2$ and hence $3 \mid q$. Thus $3$ divides both $p$ and $q$, contradicting $\gcd(p, q) = 1$. Therefore $\sqrt{3}$ is irrational.
3. Prove by weak induction that $\sum_{i=0}^{n} 2^i = 2^{n+1} - 1$ for all $n \ge 0$.
   - Answer: Base case ($n = 0$): LHS $= 2^0 = 1$ and RHS $= 2^{0+1} - 1 = 1$, so $P(0)$ holds. Inductive step: fix $k \ge 0$ and assume $\sum_{i=0}^{k} 2^i = 2^{k+1} - 1$. Then $\sum_{i=0}^{k+1} 2^i = (2^{k+1} - 1) + 2^{k+1} = 2 \cdot 2^{k+1} - 1 = 2^{k+2} - 1$, which is $P(k + 1)$. By weak induction, the identity holds for all $n \ge 0$.
4. Prove by strong induction that every integer $n \ge 28$ can be formed using 5-cent and 8-cent stamps (DMOI3 Section 2.5).
   - Answer: Base cases (5 consecutive values): $28 = 4(5) + 1(8)$, $29 = 1(5) + 3(8)$, $30 = 6(5)$, $31 = 3(5) + 2(8)$, and $32 = 4(8)$. Inductive step: fix $k \ge 32$ and assume every integer $m$ with $28 \le m \le k$ can be formed. Then $m = (k + 1) - 5 = k - 4$ satisfies $28 \le m \le k$, so by the strong IH we can form $k - 4$ cents and add one 5-cent stamp to get $k + 1$ cents. By strong induction, every $n \ge 28$ can be formed (and $27$ cannot).
