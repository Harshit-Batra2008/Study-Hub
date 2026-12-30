# Probability & Statistics Study Notes (College Priority - P0)

> Status: Hosted on Study Hub. Pair with **Harvard Stat 110** and **Khan Academy Math** for full lectures and extra problem sets.

## Overview
- **Covers**: Counting, probability axioms, conditional probability, Bayes' theorem, random variables, common distributions, expectation/variance, and limit theorems.
- **Why it matters**: Core college coursework and foundation for randomized algorithms, hashing analysis, and machine learning.
- **Prerequisites**: Basic algebra, sets, and introductory calculus (derivatives and single integrals for continuous PDFs).
- **Outcomes**: Model uncertain events, compute conditional probabilities cleanly, choose the right distribution, and check assumptions before applying formulas.

## 1. Sample Spaces & Probability Axioms
- **Sample space ($S$)**: Set of all possible outcomes of an experiment.
- **Event ($A$)**: Any subset $A \subseteq S$.
- **Three axioms**:
  1. $0 \le P(A) \le 1$
  2. $P(S) = 1$
  3. For mutually exclusive events ($A \cap B = \emptyset$): $P(A \cup B) = P(A) + P(B)$.
- **Useful rules**:
  - Complement: $P(A^c) = 1 - P(A)$
  - Inclusion-exclusion: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
  - Equally likely outcomes: $P(A) = \frac{|A|}{|S|}$ (only when symmetry guarantees equal probability!).

## 2. Conditional Probability, Independence & Bayes' Theorem
- **Conditional probability**: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ for $P(B) > 0$.
- **Multiplication rule**: $P(A \cap B) = P(A \mid B)\,P(B)$.
- **Independence**: $A$ and $B$ are independent iff $P(A \cap B) = P(A)P(B)$. Do **not** confuse with mutually exclusive! If $P(A) > 0$ and $P(B) > 0$, mutually exclusive events are strongly dependent.
- **Law of Total Probability** (partition $B_1, \dots, B_k$ of $S$):
  $$P(A) = \sum_{i=1}^{k} P(A \mid B_i)\,P(B_i)$$
- **Bayes' Theorem**:
  $$P(B_j \mid A) = \frac{P(A \mid B_j)\,P(B_j)}{\sum_{i=1}^{k} P(A \mid B_i)\,P(B_i)}$$

### Solved Example 1: Medical Test (Base-Rate Fallacy)
A disease affects $1\%$ of people ($P(D) = 0.01$). A test detects $95\%$ of sick people ($P(+ \mid D) = 0.95$) and falsely flags $5\%$ of healthy people ($P(+ \mid D^c) = 0.05$). Find $P(D \mid +)$.
1. $P(+) = 0.95(0.01) + 0.05(0.99) = 0.0095 + 0.0495 = 0.059$.
2. $P(D \mid +) = \frac{0.0095}{0.059} \approx 0.161$ ($16.1\%$, not $95\%$!).
- **Key insight**: Always multiply by the prior $P(D)$. Low base rates create many false positives.

## 3. Random Variables, Expectation & Variance
- **Discrete RV ($X$)**: Takes countable values; PMF $p(x) = P(X = x)$ with $\sum_x p(x) = 1$.
- **Continuous RV ($X$)**: PDF $f(x) \ge 0$ with $\int_{-\infty}^{\infty} f(x)\,dx = 1$, and $P(X = x) = 0$ at a single point! Probabilities are areas: $P(a \le X \le b) = \int_a^b f(x)\,dx$.
- **CDF**: $F(x) = P(X \le x)$ (non-decreasing, goes from $0$ to $1$).
- **Expectation**: $E[X] = \sum_x x\,p(x)$ (discrete) or $\int x f(x)\,dx$ (continuous).
- **Linearity of expectation (ALWAYS holds, even when dependent!)**:
  $$E[aX + bY + c] = aE[X] + bE[Y] + c$$
- **Variance**: $\mathrm{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2$.
- **Scaling**: $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$.
- **Additivity**: $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ only when uncorrelated / independent (otherwise add $2\,\mathrm{Cov}(X, Y)$).

### Solved Example 2: Linearity of Expectation
Toss a fair coin 3 times. Let $X$ be the number of heads. Write $X = I_1 + I_2 + I_3$ where $I_k = 1$ if toss $k$ is heads, else $0$.
- $E[I_k] = P(I_k = 1) = 0.5$.
- $E[X] = E[I_1] + E[I_2] + E[I_3] = 1.5$.

## 4. Core Probability Distributions (Formula Sheet)

| Distribution | Models | Mean $E[X]$ | Variance $\mathrm{Var}(X)$ | Key Formula |
| :--- | :--- | :--- | :--- | :--- |
| **Bernoulli($p$)** | Single success/fail trial | $p$ | $p(1-p)$ | $P(X=1)=p$ |
| **Binomial($n,p$)** | # successes in $n$ indep. trials | $np$ | $np(1-p)$ | $\binom{n}{k}p^k(1-p)^{n-k}$ |
| **Geometric($p$)** | Trials until 1st success (1,2,...) | $1/p$ | $(1-p)/p^2$ | $(1-p)^{k-1}p$ |
| **Poisson($\lambda$)** | Rare event count in interval | $\lambda$ | $\lambda$ | $e^{-\lambda}\lambda^k / k!$ |
| **Uniform($a,b$)** | Equal density on $[a,b]$ | $(a+b)/2$ | $(b-a)^2/12$ | $f(x) = 1/(b-a)$ |
| **Exponential($\lambda$)** | Time until next Poisson event | $1/\lambda$ | $1/\lambda^2$ | $\lambda e^{-\lambda x}, x \ge 0$ |
| **Normal($\mu,\sigma^2$)** | Bell curve / CLT limit | $\mu$ | $\sigma^2$ | $Z = (X - \mu)/\sigma$ |

## 5. Limit Theorems & Statistics Essentials
- **Law of Large Numbers (LLN)**: Sample mean $\bar{X}_n \to \mu$ as $n \to \infty$.
- **Central Limit Theorem (CLT)**: For i.i.d. RVs with finite $\mu, \sigma^2$, $\frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} \to N(0, 1)$ as $n$ grows.
- **Sample vs population**: Population variance divides by $N$; unbiased sample variance $s^2$ divides by $n - 1$.
- **Correlation $\ne$ causation**: High Pearson $r$ measures linear association only.

## 6. Common Mistakes
1. Confusing $P(A \mid B)$ with $P(B \mid A)$ (prosecutor's / base-rate fallacy).
2. Treating mutually exclusive events as independent.
3. Forgetting to square the constant in $\mathrm{Var}(aX) = a^2\mathrm{Var}(X)$.
4. Treating a continuous PDF value $f(x)$ as a probability (it can exceed $1$!).
5. Adding variances without checking independence.

## 7. Quick Self-Check Questions
1. If $P(A) = 0.4$, $P(B) = 0.5$, and $A, B$ are independent, what is $P(A \cup B)$?
   - Answer: $0.4 + 0.5 - (0.4)(0.5) = 0.7$.
2. What is the probability of rolling two dice and getting a sum of 7?
   - Answer: 6 favorable pairs out of 36 outcomes $= 1/6$.
3. Does $E[X + Y] = E[X] + E[Y]$ require independence?
   - Answer: No. Linearity of expectation always holds.

## External Resources
- Harvard Stat 110: https://stat110.hsites.harvard.edu/
- Khan Academy Probability & Math: https://www.khanacademy.org/math
- MIT 6.042J (discrete probability unit): https://openlearninglibrary.mit.edu/courses/course-v1:OCW+6.042J+2T2019/about
