# Chapter 1: Logic and Quantifiers

> **Course alignment:** Standard university CS Discrete Structures (verified against DMOI3 Sections 0.2 and 3.1, and MIT 6.042J Chapter 1 topic outline). Full predicate logic and inference rules beyond Modus Ponens extend DMOI3, which flags them as outside its core text.

## 1.1 Propositions and Atomic vs Molecular Statements

A **proposition** (or **statement**) is a declarative sentence that is unambiguously either **true (`T`)** or **false (`F`)**, never both and never neither.

| Sentence | Proposition? | Truth value / Reason |
| --- | --- | --- |
| `2 + 3 = 5` | Yes | `T` |
| `7` is an even integer. | Yes | `F` |
| Every integer greater than `2` is the sum of two primes. | Yes | Unknown (Goldbach's conjecture), yet definitely `T` or `F` |
| Close the door! | No | Imperative command |
| What time does lecture start? | No | Question |
| `x + 3 = 7` | No | Open sentence (depends on `x`; becomes a proposition once `x` is assigned or quantified) |
| "This sentence is false." | No | Paradox (cannot consistently be `T` or `F`) |

An **atomic proposition** cannot be broken into simpler propositions (e.g., `P`: "The server is running"). A **molecular (compound) proposition** combines atomic propositions using logical operators.

## 1.2 Logical Operators and Truth Tables

Let `P` and `Q` be propositional variables. The six standard operators are:

1. **Negation** ($\neg P$, "not `P`"): flips the truth value.
2. **Conjunction** ($P \land Q$, "`P` and `Q`"): true only when both are true.
3. **Disjunction** ($P \lor Q$, "`P` or `Q`", **inclusive or**): true when at least one is true.
4. **Exclusive Or** ($P \oplus Q$, "`P` xor `Q`"): true when **exactly one** is true.
5. **Conditional / Implication** ($P \to Q$, "if `P`, then `Q`"): false **only** when hypothesis `P` is true and conclusion `Q` is false.
6. **Biconditional** ($P \leftrightarrow Q$, "`P` if and only if `Q`"): true when `P` and `Q` share the same truth value.

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \oplus Q$ | $P \to Q$ | $P \leftrightarrow Q$ |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| T | T | F | T | T | F | T | T |
| T | F | F | F | T | T | F | F |
| F | T | T | F | T | T | T | F |
| F | F | T | F | F | F | T | T |

### Why is `F -> T` and `F -> F` True? (Vacuous Truth)
Think of $P \to Q$ as a contract: "If you pass the exam (`P`), I will give you a certificate (`Q`)."
- If you pass and receive it (`T, T`): promise kept (`T`).
- If you pass and do not receive it (`T, F`): promise broken (`F`).
- If you do not pass (`F, T` or `F, F`): the promise was not violated, regardless of what happens (`T`).

In code, `if (x != 0) assert(x * x > 0);` holds vacuously whenever `x == 0`.

### Precedence Order
Unless overridden by parentheses, standard precedence from highest to lowest is:
$$\neg \quad > \quad \land \quad > \quad \lor, \oplus \quad > \quad \to \quad > \quad \leftrightarrow$$
In proofs and programming conditions, always add parentheses when mixing $\land$, $\lor$, and $\to$.

## 1.3 Tautology, Contradiction, and Contingency

Every compound proposition falls into exactly one of three classes:
- **Tautology**: True on every row of its truth table. Example: $P \lor \neg P$ (Law of Excluded Middle).
- **Contradiction**: False on every row of its truth table. Example: $P \land \neg P$.
- **Contingency**: True on some rows and false on others. Example: $P \to Q$.

### Worked Truth Table Check: $((P \to Q) \land P) \to Q$
| $P$ | $Q$ | $P \to Q$ | $(P \to Q) \land P$ | $((P \to Q) \land P) \to Q$ |
| :-: | :-: | :-: | :-: | :-: |
| T | T | T | T | **T** |
| T | F | F | F | **T** |
| F | T | T | F | **T** |
| F | F | T | F | **T** |

All four rows evaluate to `T`, so this formula is a **tautology** (the truth-table justification of Modus Ponens).

## 1.4 Logical Equivalence and Standard Laws

Two propositions $A$ and $B$ are **logically equivalent**, written $A \equiv B$, if $A \leftrightarrow B$ is a tautology (they have identical truth-table columns).

| Law Name | Conjunction / And Form | Disjunction / Or Form |
| --- | --- | --- |
| Identity | $P \land T \equiv P$ | $P \lor F \equiv P$ |
| Domination | $P \land F \equiv F$ | $P \lor T \equiv T$ |
| Idempotent | $P \land P \equiv P$ | $P \lor P \equiv P$ |
| Negation (Complement) | $P \land \neg P \equiv F$ | $P \lor \neg P \equiv T$ |
| Double Negation | $\neg(\neg P) \equiv P$ | (self-dual) |
| Commutative | $P \land Q \equiv Q \land P$ | $P \lor Q \equiv Q \lor P$ |
| Associative | $(P \land Q) \land R \equiv P \land (Q \land R)$ | $(P \lor Q) \lor R \equiv P \lor (Q \lor R)$ |
| Distributive | $P \land (Q \lor R) \equiv (P \land Q) \lor (P \land R)$ | $P \lor (Q \land R) \equiv (P \lor Q) \land (P \lor R)$ |
| **De Morgan's Laws** | $\neg(P \land Q) \equiv \neg P \lor \neg Q$ | $\neg(P \lor Q) \equiv \neg P \land \neg Q$ |
| **Absorption** | $P \land (P \lor Q) \equiv P$ | $P \lor (P \land Q) \equiv P$ |

Useful derived equivalences involving $\to$, $\leftrightarrow$, and $\oplus$:
- **Conditional equivalence**: $P \to Q \equiv \neg P \lor Q$
- **Negated implication**: $\neg(P \to Q) \equiv P \land \neg Q$ (NOT $P \to \neg Q$!)
- **Contrapositive**: $P \to Q \equiv \neg Q \to \neg P$
- **Biconditional**: $P \leftrightarrow Q \equiv (P \to Q) \land (Q \to P) \equiv (P \land Q) \lor (\neg P \land \neg Q)$
- **Exclusive or**: $P \oplus Q \equiv (P \lor Q) \land \neg(P \land Q) \equiv \neg(P \leftrightarrow Q)$

### Worked Equivalence Proof (Without Truth Tables)
Prove that $\neg(P \lor (\neg P \land Q)) \equiv \neg P \land \neg Q$.

$$\begin{aligned}
\neg(P \lor (\neg P \land Q))
&\equiv \neg P \land \neg(\neg P \land Q) && \text{(De Morgan)} \\
&\equiv \neg P \land (\neg(\neg P) \lor \neg Q) && \text{(De Morgan)} \\
&\equiv \neg P \land (P \lor \neg Q) && \text{(Double Negation)} \\
&\equiv (\neg P \land P) \lor (\neg P \land \neg Q) && \text{(Distributive)} \\
&\equiv F \lor (\neg P \land \neg Q) && \text{(Negation)} \\
&\equiv \neg P \land \neg Q && \text{(Identity)}
\end{aligned}$$

Notice how clean algebraic rewriting beats a 4-row or 8-row truth table when many variables appear.

## 1.5 Converse, Inverse, and Contrapositive

Given an implication $P \to Q$:

| Variant | Formula | Equivalent to $P \to Q$? |
| --- | --- | --- |
| Original | $P \to Q$ | Yes (itself) |
| **Contrapositive** | $\neg Q \to \neg P$ | **Yes (ALWAYS)** |
| **Converse** | $Q \to P$ | **No** (independent) |
| **Inverse** | $\neg P \to \neg Q$ | **No** (independent, but equivalent to the converse!) |

| $P$ | $Q$ | $P \to Q$ | $\neg Q \to \neg P$ | $Q \to P$ | $\neg P \to \neg Q$ |
| :-: | :-: | :-: | :-: | :-: | :-: |
| T | T | T | T | T | T |
| T | F | **F** | **F** | T | T |
| F | T | T | T | **F** | **F** |
| F | F | T | T | T | T |

Concrete example (with domain $x \in \mathbb{Z}$):
- Original: "If $x$ is divisible by $4$, then $x$ is even." (**True**)
- Contrapositive: "If $x$ is odd, then $x$ is not divisible by $4$." (**True**)
- Converse: "If $x$ is even, then $x$ is divisible by $4$." (**False**, counterexample $x = 6$)
- Inverse: "If $x$ is not divisible by $4$, then $x$ is odd." (**False**, counterexample $x = 6$)

Note that the converse and inverse are contrapositives of each other, which is why their columns match.

## 1.6 Predicates and Quantifiers

A **predicate** $P(x)$ is a propositional function: given a value for $x$ from a specified **domain of discourse** $D$, $P(x)$ evaluates to `T` or `F`. Example: $P(x)$: "$x^2 > x$" on $D = \mathbb{R}$.

Two quantifiers turn predicates into propositions:
- **Universal quantifier** ($\forall x \in D,\, P(x)$): "For all `x` in `D`, $P(x)$ is true."
  - False if **even one** counterexample $c \in D$ makes $P(c)$ false.
- **Existential quantifier** ($\exists x \in D,\, P(x)$): "There exists at least one `x` in `D` such that $P(x)$ is true."
  - True if **even one** witness $w \in D$ makes $P(w)$ true.
- (Convenience notation) **Uniqueness quantifier** ($\exists! x \in D,\, P(x)$): "There exists a unique `x` in `D` such that $P(x)$ is true."

### Domain Sensitivity
Always state the domain! Consider $\exists x,\, x^2 = 2$:
- Over $D = \mathbb{Q}$: **False**.
- Over $D = \mathbb{R}$: **True** (witness $x = \sqrt{2}$).

### Classic Pairing Mistakes in English-to-Logic Translation
- Universal restriction uses $\to$, NOT $\land$:
  - "All CS students take DS" is $\forall x\, (CS(x) \to DS(x))$.
  - Writing $\forall x\, (CS(x) \land DS(x))$ falsely claims *everyone in the universe* is a CS student!
- Existential restriction uses $\land$, NOT $\to$:
  - "Some CS student loves math" is $\exists x\, (CS(x) \land Math(x))$.
  - Writing $\exists x\, (CS(x) \to Math(x))$ is trivially true if *any* non-CS student exists!

## 1.7 Nested Quantifiers (Order Matters!)

When quantifiers are stacked, read left to right as a two-player game: $\forall$ lets an adversary choose the worst value, while $\exists$ lets you respond with a witness that can depend on all variables already chosen to its left.

Compare these on domain $D = \mathbb{Z}$:

| Statement | English meaning | Truth on $\mathbb{Z}$ | Reason |
| --- | --- | :-: | --- |
| $\forall x \forall y\, (x + y = y + x)$ | Addition commutes for all pairs | T | Same order works |
| $\exists x \exists y\, (x + y = 5)$ | Some pair sums to `5` | T | Witness `(2, 3)` |
| $\forall x \exists y\, (x + y = 0)$ | Every integer has an additive inverse | **T** | Given `x`, pick `y = -x` |
| $\exists y \forall x\, (x + y = 0)$ | One single `y` cancels every `x` | **F** | Whatever `y` you pick, pick `x = 1 - y` |
| $\forall x \exists y\, (y > x)$ | There is no largest integer | **T** | Given `x`, pick `y = x + 1` |
| $\exists y \forall x\, (y > x)$ | Some integer beats every integer | **F** | Given `y`, adversary picks `x = y` |

Key rule: **Two $\forall$'s commute, and two $\exists$'s commute, but swapping $\forall$ and $\exists$ changes meaning.** Specifically, $\exists y \forall x\, P(x, y) \implies \forall x \exists y\, P(x, y)$ always holds, while the converse generally fails!

## 1.8 Negating Quantified Statements (De Morgan for Quantifiers)

Moving $\neg$ past a quantifier flips the quantifier and negates the body:
$$\neg(\forall x\, P(x)) \equiv \exists x\, \neg P(x)$$
$$\neg(\exists x\, P(x)) \equiv \forall x\, \neg P(x)$$

### Worked Nested Quantifier Negations
1. Negate "Every student has a favorite algorithm": $\forall s \exists a\, F(s, a)$.
   $$\neg(\forall s \exists a\, F(s, a)) \equiv \exists s\, \neg(\exists a\, F(s, a)) \equiv \exists s \forall a\, \neg F(s, a)$$
   English: "There is at least one student who does not favor any algorithm."
2. Negate the definition of a limit ($\forall \epsilon > 0\, \exists \delta > 0\, \forall x\, (0 < |x - c| < \delta \to |f(x) - L| < \epsilon)$):
   Push $\neg$ inside step by step, remembering $\neg(A \to B) \equiv A \land \neg B$:
   $$\exists \epsilon > 0\, \forall \delta > 0\, \exists x\, (0 < |x - c| < \delta \land |f(x) - L| \ge \epsilon)$$

## 1.9 Rules of Inference and Formal Deductions

An **argument** lists premises $P_1, P_2, \dots, P_k$ and a conclusion $C$. It is **valid** iff $(P_1 \land P_2 \land \dots \land P_k) \to C$ is a tautology. (Validity checks logical form, not whether the premises are actually true in real life.)

| Rule Name | Premises | Conclusion | Tautology Form |
| --- | --- | --- | --- |
| **Modus Ponens** | $P,\; P \to Q$ | $Q$ | $(P \land (P \to Q)) \to Q$ |
| **Modus Tollens** | $\neg Q,\; P \to Q$ | $\neg P$ | $(\neg Q \land (P \to Q)) \to \neg P$ |
| **Hypothetical Syllogism** | $P \to Q,\; Q \to R$ | $P \to R$ | $((P \to Q) \land (Q \to R)) \to (P \to R)$ |
| **Disjunctive Syllogism** | $P \lor Q,\; \neg P$ | $Q$ | $((P \lor Q) \land \neg P) \to Q$ |
| Addition | $P$ | $P \lor Q$ | $P \to (P \lor Q)$ |
| Simplification | $P \land Q$ | $P$ | $(P \land Q) \to P$ |
| Conjunction | $P,\; Q$ | $P \land Q$ | $((P) \land (Q)) \to (P \land Q)$ |
| **Resolution** | $P \lor Q,\; \neg P \lor R$ | $Q \lor R$ | $((P \lor Q) \land (\neg P \lor R)) \to (Q \lor R)$ |

*(Resolution is the backbone of automated theorem provers and SAT/Prolog solvers.)*

Predicate inference rules allow stepping between quantifiers and specific elements (domain $D$):
- **Universal Instantiation (UI)**: From $\forall x\, P(x)$, conclude $P(c)$ for any $c \in D$.
- **Universal Generalization (UG)**: From $P(c)$ proved for an **arbitrary** $c \in D$, conclude $\forall x\, P(x)$.
- **Existential Instantiation (EI)**: From $\exists x\, P(x)$, introduce a fresh name $c \in D$ with $P(c)$.
- **Existential Generalization (EG)**: From $P(c)$ for some $c \in D$, conclude $\exists x\, P(x)$.

### Worked Formal Deduction
Premises: (1) $P \to Q$, (2) $\neg R \to \neg Q$, (3) $P \lor S$, (4) $\neg S$. Show $R$.

| Step | Statement | Justification |
| :-: | --- | --- |
| 1 | $P \lor S$ | Premise 3 |
| 2 | $\neg S$ | Premise 4 |
| 3 | $P$ | Disjunctive Syllogism (1, 2) |
| 4 | $P \to Q$ | Premise 1 |
| 5 | $Q$ | Modus Ponens (3, 4) |
| 6 | $\neg R \to \neg Q$ | Premise 2 |
| 7 | $Q \to R$ | Contrapositive of (6) |
| 8 | $R$ | Modus Ponens (5, 7) |

### Two Classic Logical Fallacies (INVALID Forms)
- **Affirming the Consequent**: From $P \to Q$ and $Q$, concluding $P$. Fails when $P = F, Q = T$. ("If it rains, the street is wet. The street is wet. Therefore it rained." Wrong: a sprinkler could be on.)
- **Denying the Antecedent**: From $P \to Q$ and $\neg P$, concluding $\neg Q$. Fails when $P = F, Q = T$. ("If it rains, the street is wet. It did not rain. Therefore the street is dry." Wrong for the same reason.)

## 1.10 Common Pitfalls and Self-Check Problems

1. **Pitfall**: Negating $P \to Q$ as $P \to \neg Q$. Correct negation: $P \land \neg Q$.
2. **Pitfall**: Confusing inclusive $\lor$ with exclusive $\oplus$ when translating English "or." In mathematics, "or" defaults to inclusive $\lor$ unless stated otherwise.
3. **Practice A**: Build the truth table for $(P \to Q) \land (Q \to R)$ vs $P \to R$ to confirm Hypothetical Syllogism holds.
   - Answer: On all 8 rows of $(P, Q, R)$ in order `TTT, TTF, TFT, TFF, FTT, FTF, FFT, FFF`, $(P \to Q) \land (Q \to R)$ is `T, F, F, F, T, T, T, T` and $P \to R$ is `T, F, T, F, T, T, T, T`. Every row where $(P \to Q) \land (Q \to R)$ is `T` also has $P \to R = T$ (the only rows where $P \to R$ is `F`, namely `TTF` and `TFF`, have the premise `F`), so $((P \to Q) \land (Q \to R)) \to (P \to R)$ is a tautology (all 8 rows `T`).
4. **Practice B**: Negate $\forall x \in \mathbb{R}\, \exists y \in \mathbb{R}\, (x + y = 1 \land y > 0)$.
   - *Hint*: $\exists x \in \mathbb{R}\, \forall y \in \mathbb{R}\, (x + y \ne 1 \lor y \le 0)$.
   - Answer: Pushing $\neg$ past $\forall$, $\exists$, and applying De Morgan's law to the conjunction yields $\exists x \in \mathbb{R}\, \forall y \in \mathbb{R}\, (x + y \ne 1 \lor y \le 0)$. Over $\mathbb{R}$, this negation is **true** (for example, $x = 1$ forces any solution of $x + y = 1$ to have $y = 0 \le 0$; in fact any $x \ge 1$ works).
5. **Practice C**: Given premises $(\neg A \lor B)$, $(A \lor C)$, and $\neg B$, derive $C$ in three lines using Resolution and Disjunctive Syllogism.
   - Answer: (1) $B \lor C$ by Resolution on premises $(\neg A \lor B)$ and $(A \lor C)$; (2) $\neg B$ (given premise); (3) $C$ by Disjunctive Syllogism on (1) and (2).
