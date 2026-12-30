# Chapter 1: Probability Foundations

> **Prerequisites:** Basic set theory (subsets, unions, intersections, complements) and elementary algebra.
> **Primary Alignment:** Penn State STAT 414 (Lessons 01, 02, 04, 05, 06); MIT 18.05 (Classes 2, 3); Blitzstein & Hwang (Chapters 1, 2).

## 1.1 Random Experiments, Sample Spaces, and Events

A **random experiment** is a process or observation whose exact outcome cannot be predicted with certainty beforehand, even when performed under identical conditions. Examples include tossing a coin, timing a web server response, or selecting a manufactured chip for defect testing.

- **Sample space ($S$, sometimes denoted $\Omega$):** The set of all possible elementary outcomes of the experiment.
  - *Finite discrete:* Tossing a coin twice gives $S = \{HH, HT, TH, TT\}$.
  - *Countably infinite discrete:* Counting coin tosses until the first head gives $S = \{1, 2, 3, \ldots\}$.
  - *Continuous:* Measuring the lifetime (in hours) of an LED gives $S = [0, \infty)$.
- **Event ($A$):** Any subset $A \subseteq S$. (In measure-theoretic probability for continuous spaces, we restrict to measurable subsets; for standard undergraduate work, all intervals and their countable unions/intersections qualify.)
  - An event $A$ **occurs** if the realized outcome $\omega \in S$ satisfies $\omega \in A$.
  - The empty set $\emptyset$ is the **impossible event**; the entire space $S$ is the **certain event**.
  - A singleton $\{\omega\}$ is a **simple (elementary) event**.

### Set Operations in Probability Language

Let $A, B \subseteq S$ be events. Every Boolean operation on sets corresponds to a logical statement about events:

| Set Notation | Name | Event Meaning |
| :--- | :--- | :--- |
| $A \cup B$ | Union | $A$ occurs, or $B$ occurs, or both |
| $A \cap B$ (or $AB$) | Intersection | Both $A$ and $B$ occur |
| $A^c$ (or $A'$, $\bar{A}$) | Complement | $A$ does not occur ($S \setminus A$) |
| $A \setminus B = A \cap B^c$ | Difference | $A$ occurs, and $B$ does not occur |
| $A \cap B = \emptyset$ | Mutually exclusive (disjoint) | $A$ and $B$ cannot occur together |
| $A \subseteq B$ | Subset | Whenever $A$ occurs, $B$ must occur |

A collection of events $B_1, B_2, \ldots, B_k$ forms a **partition** of $S$ if:
1. They are pairwise mutually exclusive: $B_i \cap B_j = \emptyset$ for all $i \ne j$.
2. They are collectively exhaustive: $\bigcup_{i=1}^{k} B_i = S$.
3. Typically we also require $P(B_i) > 0$ when conditioning on partition members.

### De Morgan's Laws

For any collection of events $\{A_i\}$:
$$(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c$$
More generally:
$$\left(\bigcup_{i} A_i\right)^c = \bigcap_{i} A_i^c, \qquad \left(\bigcap_{i} A_i\right)^c = \bigcup_{i} A_i^c$$

*Proof sketch of $(A \cup B)^c = A^c \cap B^c$:* An outcome $\omega$ belongs to $(A \cup B)^c$ iff $\omega$ is not in $A \cup B$, which holds iff ($\omega \notin A$ and $\omega \notin B$), which holds iff $\omega \in A^c \cap B^c$. The second law follows by replacing $A, B$ with $A^c, B^c$ and taking complements.

De Morgan's laws are extraordinarily useful for **"at least one"** problems: "none of the events occur" is $\bigcap_i A_i^c = (\bigcup_i A_i)^c$.

## 1.2 Interpretations of Probability

Before writing the axioms, it helps to recognize three ways mathematicians and engineers interpret the number $P(A)$:

1. **Classical (Symmetry):** If $S$ is finite and all outcomes are equally likely, $P(A) = |A|/|S|$.
2. **Frequentist (Long-run relative frequency):** If an experiment is repeated independently $n$ times, $P(A) = \lim_{n \to \infty} n_A / n$, where $n_A$ counts occurrences of $A$.
3. **Bayesian (Degree of belief):** $P(A)$ quantifies rational uncertainty about $A$ given current information, updated as evidence arrives via Bayes' Theorem.

All three interpretations satisfy the exact same mathematical rules: Kolmogorov's axioms.

## 1.3 Kolmogorov's Axioms and Derived Theorems

A **probability measure** (or probability function) $P$ assigns a real number $P(A)$ to every event $A$ in $S$ such that:

1. **Axiom 1 (Non-negativity):** $P(A) \ge 0$ for every event $A$.
2. **Axiom 2 (Normalization):** $P(S) = 1$.
3. **Axiom 3 (Countable Additivity):** For any countably infinite sequence of pairwise mutually exclusive events $A_1, A_2, A_3, \ldots$ (meaning $A_i \cap A_j = \emptyset$ for all $i \ne j$),
   $$P\left(\bigcup_{i=1}^{\infty} A_i\right) = \sum_{i=1}^{\infty} P(A_i).$$

Notice that the upper bound $P(A) \le 1$, the value $P(\emptyset) = 0$, and the complement rule are **not** axioms; they are *theorems* derived from Axioms 1 to 3.

### Theorem 1.1: Probability of the Empty Set
$$P(\emptyset) = 0$$
*Proof:* Take the pairwise disjoint sequence $A_1 = S, A_2 = \emptyset, A_3 = \emptyset, \ldots$. Their union is $S$. By Axioms 2 and 3,
$$1 = P(S) = P(S) + \sum_{i=2}^{\infty} P(\emptyset) = 1 + \sum_{i=2}^{\infty} P(\emptyset).$$
The infinite sum of non-negative numbers $P(\emptyset) \ge 0$ equals $0$, which is possible only if $P(\emptyset) = 0$. $\square$

### Theorem 1.2: Finite Additivity
If $A_1, \ldots, A_k$ are pairwise mutually exclusive, then
$$P\left(\bigcup_{i=1}^{k} A_i\right) = \sum_{i=1}^{k} P(A_i).$$
*Proof:* Set $A_i = \emptyset$ for all $i > k$. Apply Axiom 3 and Theorem 1.1 ($P(\emptyset) = 0$): all tail terms vanish. $\square$

### Theorem 1.3: Complement Rule
$$P(A^c) = 1 - P(A)$$
*Proof:* $A$ and $A^c$ are disjoint and $A \cup A^c = S$. By Axiom 2 and Theorem 1.2, $1 = P(S) = P(A) + P(A^c)$, so $P(A^c) = 1 - P(A)$. $\square$

### Theorem 1.4: Probability Bounds
$$0 \le P(A) \le 1$$
*Proof:* Axiom 1 gives $P(A) \ge 0$ and also $P(A^c) \ge 0$. By Theorem 1.3, $1 - P(A) \ge 0$, so $P(A) \le 1$. $\square$

### Theorem 1.5: Difference Rule and Monotonicity
If $A \subseteq B$, then $P(B \setminus A) = P(B) - P(A)$ and $P(A) \le P(B)$.
*Proof:* Decompose $B$ into two disjoint pieces: $B = A \cup (B \setminus A)$. By finite additivity, $P(B) = P(A) + P(B \setminus A)$, hence $P(B \setminus A) = P(B) - P(A)$. Since $P(B \setminus A) \ge 0$ by Axiom 1, we obtain $P(A) \le P(B)$. $\square$

### Theorem 1.6: Inclusion-Exclusion Principle
For any two events $A$ and $B$:
$$P(A \cup B) = P(A) + P(B) - P(A \cap B).$$
*Proof:* Write $A \cup B$ as the disjoint union $A \cup (B \setminus A)$. Using finite additivity and noticing $B \setminus A = B \setminus (A \cap B)$ with $(A \cap B) \subseteq B$,
$$P(A \cup B) = P(A) + P(B \setminus (A \cap B)) = P(A) + P(B) - P(A \cap B). \quad \square$$

For **three events** $A, B, C$:
$$P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A \cap B) - P(A \cap C) - P(B \cap C) + P(A \cap B \cap C).$$
In general, for $n$ events, add single probabilities, subtract all pairwise intersections, add all triple intersections, and alternate signs through $(-1)^{n-1} P(A_1 \cap \cdots \cap A_n)$.

### Theorem 1.7: Boole's Inequality (Union Bound)
For any (not necessarily disjoint) countable sequence of events $A_1, A_2, \ldots$:
$$P\left(\bigcup_{i=1}^{\infty} A_i\right) \le \sum_{i=1}^{\infty} P(A_i).$$
*Proof sketch:* Construct disjoint sets $E_1 = A_1$ and $E_i = A_i \setminus \bigcup_{j=1}^{i-1} A_j$ for $i \ge 2$. Then $\bigcup E_i = \bigcup A_i$ and $E_i \subseteq A_i$. By Axiom 3 and monotonicity (Theorem 1.5), $P(\bigcup A_i) = \sum P(E_i) \le \sum P(A_i)$. $\square$

The union bound is a workhorse in computer science (randomized algorithms, error probabilities) because it requires **zero** independence assumptions.

## 1.4 Equally Likely Outcomes (and When Symmetry Fails)

If $S$ is finite with $|S| = N$ equally likely outcomes, Axiom 2 and finite additivity force each outcome $\omega$ to have probability $P(\{\omega\}) = 1/N$. Therefore, for any event $A \subseteq S$:
$$P(A) = \frac{|A|}{|S|}.$$

**Warning:** Do not apply $|A|/|S|$ blindly! A classic mistake is modeling the **sum of two fair six-sided dice** using $S_{\text{sum}} = \{2, 3, \ldots, 12\}$ and claiming $P(\text{sum} = 7) = 1/11$. Those 11 sums are *not* equally likely. The symmetric sample space is the 36 ordered pairs $\{(i, j) : 1 \le i, j \le 6\}$, where 6 pairs sum to 7, giving $P(\text{sum} = 7) = 6/36 = 1/6$.

## 1.5 Conditional Probability and the Multiplication Rule

When we learn that an event $B$ has occurred (with $P(B) > 0$), outcomes outside $B$ become impossible, so we rescale probabilities relative to $B$.

**Definition (Conditional Probability):** For events $A, B$ with $P(B) > 0$:
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)}.$$

For fixed $B$ with $P(B) > 0$, the function $Q(A) = P(A \mid B)$ is itself a **valid probability measure** satisfying all three Kolmogorov axioms:
- $Q(A) = P(A \cap B)/P(B) \ge 0$.
- $Q(S) = P(S \cap B)/P(B) = P(B)/P(B) = 1$.
- For pairwise disjoint $\{A_i\}$, the sets $\{A_i \cap B\}$ are also pairwise disjoint, so $Q(\bigcup A_i) = P(\bigcup (A_i \cap B))/P(B) = \sum P(A_i \cap B)/P(B) = \sum Q(A_i)$.

Consequently, every theorem from Section 1.3 applies conditionally! For instance, $P(A^c \mid B) = 1 - P(A \mid B)$.

### Multiplication Rule and Chain Rule

Rearranging the definition yields the **multiplication rule**:
$$P(A \cap B) = P(B)\,P(A \mid B) = P(A)\,P(B \mid A).$$
(Note: $P(A \mid B)$ requires $P(B) > 0$; $P(B \mid A)$ requires $P(A) > 0$.)

Extending by induction gives the **chain rule** for $n$ events (provided $P(A_1 \cap \cdots \cap A_{n-1}) > 0$):
$$P(A_1 \cap A_2 \cap \cdots \cap A_n) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1 \cap A_2)\cdots P(A_n \mid A_1 \cap \cdots \cap A_{n-1}).$$

### Solved Example 1: Conditioning with Two Fair Dice
Two fair six-sided dice are rolled. Let $A = \{\text{sum} = 8\}$ and $B = \{\text{at least one die shows } 4\}$. Find $P(A)$ and $P(A \mid B)$.

1. There are $|S| = 36$ equally likely ordered pairs $(d_1, d_2)$.
2. $A = \{(2,6), (3,5), (4,4), (5,3), (6,2)\}$, so $|A| = 5$ and $P(A) = \frac{5}{36} \approx 0.1389$.
3. $B$ contains $6 + 6 - 1 = 11$ pairs (subtracting $(4,4)$ counted twice), so $P(B) = \frac{11}{36}$.
4. $A \cap B = \{(4,4)\}$, so $P(A \cap B) = \frac{1}{36}$.
5. Thus:
   $$P(A \mid B) = \frac{1/36}{11/36} = \frac{1}{11} \approx 0.0909.$$
Notice that knowing at least one die is 4 actually *lowers* the chance of summing to 8 (from 13.89% to 9.09%), because only one outcome $(4,4)$ works out of 11!

## 1.6 Independence vs. Mutual Exclusivity

**Definition (Two Independent Events):** Events $A$ and $B$ are **independent** if and only if
$$P(A \cap B) = P(A)\,P(B).$$
When $P(B) > 0$, this is equivalent to $P(A \mid B) = P(A)$: learning that $B$ occurred does not change the probability of $A$.

If $A$ and $B$ are independent, then $(A, B^c)$, $(A^c, B)$, and $(A^c, B^c)$ are also independent pairs. (For example, $P(A \cap B^c) = P(A) - P(A \cap B) = P(A) - P(A)P(B) = P(A)(1 - P(B)) = P(A)P(B^c)$.)

### Mutual Independence vs. Pairwise Independence

Events $A_1, A_2, \ldots, A_n$ are **mutually independent** if for *every* subset of indices $\{i_1, \ldots, i_k\} \subseteq \{1, \ldots, n\}$ ($k \ge 2$):
$$P(A_{i_1} \cap A_{i_2} \cap \cdots \cap A_{i_k}) = P(A_{i_1})\,P(A_{i_2})\cdots P(A_{i_k}).$$
Merely checking $P(A_i \cap A_j) = P(A_i)P(A_j)$ for all $i \ne j$ (**pairwise independence**) is **not** enough!

### Solved Example 2: Pairwise Independent, Not Mutually Independent
Toss a fair coin twice ($S = \{HH, HT, TH, TT\}$). Define:
- $A$: first toss is Heads $= \{HH, HT\}$, $P(A) = 1/2$.
- $B$: second toss is Heads $= \{HH, TH\}$, $P(B) = 1/2$.
- $C$: both tosses match $= \{HH, TT\}$, $P(C) = 1/2$.

Check pairs:
- $P(A \cap B) = P(\{HH\}) = 1/4 = P(A)P(B)$.
- $P(A \cap C) = P(\{HH\}) = 1/4 = P(A)P(C)$.
- $P(B \cap C) = P(\{HH\}) = 1/4 = P(B)P(C)$.

Every pair is independent! Yet for all three together:
$$P(A \cap B \cap C) = P(\{HH\}) = \frac{1}{4} \ne \frac{1}{8} = P(A)P(B)P(C).$$
Knowing $A$ and $B$ tells you $C$ occurs with probability $1$. Thus $A, B, C$ are pairwise independent but **not** mutually independent.

### Crucial Theorem: Independence Is NOT Mutual Exclusivity

**Theorem 1.8:** Suppose $A$ and $B$ are mutually exclusive ($A \cap B = \emptyset$) and both have positive probability ($P(A) > 0, P(B) > 0$). Then $A$ and $B$ are **dependent** (never independent).

*Proof:* Because $A \cap B = \emptyset$, Theorem 1.1 gives $P(A \cap B) = 0$. On the other hand, since $P(A) > 0$ and $P(B) > 0$, their product satisfies $P(A)P(B) > 0$. Therefore $P(A \cap B) \ne P(A)P(B)$, so $A$ and $B$ cannot be independent. $\square$

*Intuition:* If $A$ and $B$ cannot happen together, learning that $A$ occurred pushes $P(B \mid A)$ straight down to $0$. That is extreme *dependence*, not independence!

## 1.7 Law of Total Probability and Bayes' Theorem

### Theorem 1.9: Law of Total Probability (LTP)
Let $B_1, B_2, \ldots, B_k$ be a partition of $S$ with $P(B_i) > 0$ for all $i$. Then for any event $A$:
$$P(A) = \sum_{i=1}^{k} P(A \cap B_i) = \sum_{i=1}^{k} P(A \mid B_i)\,P(B_i).$$
*Proof:* Because $\{B_i\}$ partitions $S$, the sets $A \cap B_1, \ldots, A \cap B_k$ are pairwise disjoint and their union is $A \cap S = A$. By finite additivity, $P(A) = \sum_{i=1}^{k} P(A \cap B_i)$. Applying the multiplication rule to each term gives $P(A) = \sum_{i=1}^{k} P(A \mid B_i)\,P(B_i)$. $\square$

### Theorem 1.10: Bayes' Theorem
Let $B_1, B_2, \ldots, B_k$ be a partition of $S$ with $P(B_i) > 0$, and let $A$ be an event with $P(A) > 0$. For each $j \in \{1, \ldots, k\}$:
$$P(B_j \mid A) = \frac{P(A \mid B_j)\,P(B_j)}{P(A)} = \frac{P(A \mid B_j)\,P(B_j)}{\sum_{i=1}^{k} P(A \mid B_i)\,P(B_i)}.$$
*Proof:* By definition of conditional probability and the multiplication rule, $P(B_j \mid A) = \frac{P(A \cap B_j)}{P(A)} = \frac{P(A \mid B_j)P(B_j)}{P(A)}$. Substituting Theorem 1.9 into the denominator finishes the proof. $\square$

In inference terminology:
- $P(B_j)$ is the **prior probability** (before observing $A$).
- $P(A \mid B_j)$ is the **likelihood** of observing evidence $A$ if $B_j$ holds.
- $P(B_j \mid A)$ is the **posterior probability** (after observing $A$).

For a binary hypothesis ($B$ and $B^c$), **odds form** is handy:
$$\frac{P(B \mid A)}{P(B^c \mid A)} = \frac{P(B)}{P(B^c)} \cdot \frac{P(A \mid B)}{P(A \mid B^c)},$$
that is: **posterior odds = prior odds $\times$ likelihood ratio**.

### Solved Example 3: Medical Diagnostic Test (Base-Rate Fallacy)
A rare disease affects $1\%$ of a population ($P(D) = 0.01$). A screening test has $95\%$ sensitivity ($P(+ \mid D) = 0.95$) and $5\%$ false-positive rate ($P(+ \mid D^c) = 0.05$).

**Part (a):** A randomly chosen person tests positive once. Find $P(D \mid +)$.
1. Apply LTP:
   $$P(+) = P(+ \mid D)P(D) + P(+ \mid D^c)P(D^c) = (0.95)(0.01) + (0.05)(0.99) = 0.0095 + 0.0495 = 0.059.$$
2. Apply Bayes' Theorem:
   $$P(D \mid +) = \frac{0.0095}{0.059} = \frac{19}{118} \approx 0.1610 \quad (16.1\%).$$
Despite a 95% accurate test, over 83% of positive results are false positives because healthy people outnumber sick people 99 to 1. Ignoring the prior $P(D)$ is the **base-rate fallacy**.

**Part (b):** Suppose the person takes a second *conditionally independent* test (given true disease status) and tests positive again. Find $P(D \mid +, +)$.
1. $P(+, + \mid D) = 0.95^2 = 0.9025$, and $P(+, + \mid D^c) = 0.05^2 = 0.0025$.
2. $P(+, +) = (0.9025)(0.01) + (0.0025)(0.99) = 0.009025 + 0.002475 = 0.0115$.
3. $P(D \mid +, +) = \frac{0.009025}{0.0115} = \frac{361}{460} \approx 0.7848$ (78.5%).
Equivalently, using Part (a)'s posterior $19/118$ as the new prior yields the exact same result!

### Solved Example 4: Email Spam Filter (Naive Bayes Preview)
Suppose $30\%$ of incoming emails are spam ($P(S) = 0.30$, $P(H) = 0.70$ where $H = S^c$ is "ham"). The word `"free"` appears in $60\%$ of spam and $4\%$ of ham.

1. $P(\text{"free"}) = (0.60)(0.30) + (0.04)(0.70) = 0.18 + 0.028 = 0.208 = \frac{26}{125}$.
2. $P(S \mid \text{"free"}) = \frac{0.18}{0.208} = \frac{45}{52} \approx 0.8654$ (86.5%).

Now suppose `"winner"` also appears, with $P(\text{"winner"} \mid S) = 0.50$ and $P(\text{"winner"} \mid H) = 0.02$. Assuming words are conditionally independent given class (**Naive Bayes assumption**):
- $P(\text{"free"}, \text{"winner"}) = (0.60)(0.50)(0.30) + (0.04)(0.02)(0.70) = 0.09 + 0.00056 = 0.09056$.
- $P(S \mid \text{"free"}, \text{"winner"}) = \frac{0.09}{0.09056} = \frac{1125}{1132} \approx 0.9938$ (99.4%).

### Solved Example 5: The Monty Hall Problem (Formal Bayes Proof)
Three doors hide 1 car and 2 goats. You pick Door 1. The host (Monty), who **knows** where the car is, always opens a different door containing a goat. Suppose Monty opens Door 3 ($H_3$). Should you switch to Door 2?

Let $C_i$ be the event the car is behind Door $i$, with uniform prior $P(C_1) = P(C_2) = P(C_3) = 1/3$. The host's conditional probabilities are:
- $P(H_3 \mid C_1) = 1/2$ (Monty picks Door 2 or Door 3 at random).
- $P(H_3 \mid C_2) = 1$ (Monty *must* open Door 3 to avoid your Door 1 and the car at Door 2).
- $P(H_3 \mid C_3) = 0$ (Monty never reveals the car).

By LTP:
$$P(H_3) = \left(\frac{1}{2}\right)\left(\frac{1}{3}\right) + (1)\left(\frac{1}{3}\right) + (0)\left(\frac{1}{3}\right) = \frac{1}{6} + \frac{1}{3} = \frac{1}{2}.$$
By Bayes' Theorem:
$$P(C_1 \mid H_3) = \frac{1/6}{1/2} = \frac{1}{3}, \qquad P(C_2 \mid H_3) = \frac{1/3}{1/2} = \frac{2}{3}.$$
**Always switch!** Switching doubles your chance of winning from $1/3$ to $2/3$.

*Why host knowledge matters:* If Monty opened a non-selected door **purely at random** and just *happened* to reveal a goat at Door 3, then $P(H_3, \text{goat} \mid C_1) = 1/2$, $P(H_3, \text{goat} \mid C_2) = 1/2$, and $P(H_3, \text{goat} \mid C_3) = 0$. Bayes' Theorem then gives $P(C_1 \mid H_3, \text{goat}) = P(C_2 \mid H_3, \text{goat}) = 1/2$. The information comes from the host's *deliberate avoidance* of the car.

### Solved Example 6: Three-Machine Factory
Machines A, B, and C produce $50\%$, $30\%$, and $20\%$ of a factory's resistors, with defect rates $2\%$, $3\%$, and $5\%$ respectively. A resistor is defective ($D$). Find $P(D)$ and the probability it came from each machine.

1. $P(D) = (0.50)(0.02) + (0.30)(0.03) + (0.20)(0.05) = 0.010 + 0.009 + 0.010 = 0.029 = \frac{29}{1000}$.
2. Posterior probabilities:
   - $P(A \mid D) = \frac{0.010}{0.029} = \frac{10}{29} \approx 0.3448$ (34.5%).
   - $P(B \mid D) = \frac{0.009}{0.029} = \frac{9}{29} \approx 0.3103$ (31.0%).
   - $P(C \mid D) = \frac{0.010}{0.029} = \frac{10}{29} \approx 0.3448$ (34.5%).
3. Sanity check: $\frac{10 + 9 + 10}{29} = 1$. Notice Machine C makes only 20% of output yet accounts for the same share of defects as Machine A (50% of output).

## 1.8 Common Mistakes & Pitfalls

1. **Confusing $P(A \mid B)$ with $P(B \mid A)$:** The prosecutor's fallacy and base-rate fallacy both swap the conditioning direction.
2. **Confusing mutual exclusivity with independence:** Non-trivial disjoint events are strictly *dependent*.
3. **Assuming $|A|/|S|$ without checking equal likelihood:** Always verify symmetry of elementary outcomes.
4. **Assuming pairwise independence implies mutual independence:** For 3+ events, check all subsets.
5. **Forgetting to condition on the *mechanism* in Bayes problems:** As the Monty Hall random-door variant shows, the exact data-generating rule determines $P(\text{evidence} \mid H)$.

## 1.9 Quick Self-Check Questions

1. If $P(A) = 0.4$, $P(B) = 0.5$, and $A, B$ are independent, find $P(A \cup B)$ and $P(A^c \cap B^c)$.
   - *Answer:* $P(A \cup B) = 0.4 + 0.5 - (0.4)(0.5) = 0.7$. By De Morgan's law, $P(A^c \cap B^c) = 1 - 0.7 = 0.3$ (also equals $0.6 \times 0.5$).
2. Could two events both have probability $0.6$ and be mutually exclusive?
   - *Answer:* No. Otherwise $P(A \cup B) = 0.6 + 0.6 = 1.2 > 1$, violating Theorem 1.4.
3. Prove that if $A$ is independent of itself ($A$ and $A$ independent), then $P(A) \in \{0, 1\}$.
   - *Answer:* $P(A) = P(A \cap A) = P(A)^2 \implies P(A)(1 - P(A)) = 0 \implies P(A) = 0$ or $P(A) = 1$.
