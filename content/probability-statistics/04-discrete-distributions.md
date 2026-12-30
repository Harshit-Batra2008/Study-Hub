# Chapter 4: Core Discrete Distributions

> **Prerequisites:** Chapter 2 (combinations, binomial theorem) and Chapter 3 (PMF, CDF, expectation, indicator RVs, variance, MGFs).
> **Primary Alignment:** Penn State STAT 414 (Lessons 07, 10, 11, 12); MIT 18.05 (Class 4, Studio 2); Blitzstein & Hwang (Chapters 3, 4).

In Chapter 3, we treated discrete random variables generically. In practice, most problems arise from a small family of **named distributions** that share a well-defined physical "story." Knowing both the formulas *and* the exact story conditions lets you model new problems quickly without deriving every PMF from scratch.

## 4.1 Bernoulli Distribution: $\mathrm{Bernoulli}(p)$

- **Definition / Story:** A single trial with exactly two outcomes: **success** ($X = 1$, probability $p$) and **failure** ($X = 0$, probability $q = 1 - p$), where $0 \le p \le 1$.
- **Conditions:** One trial, binary outcome.
- **PMF:** $p_X(x) = p^x (1 - p)^{1 - x}$ for $x \in \{0, 1\}$ (equivalently $P(X=1)=p$, $P(X=0)=1-p$).
- **Mean & Variance (derivation):**
  - $E[X] = 1 \cdot p + 0 \cdot (1 - p) = p$.
  - $E[X^2] = 1^2 \cdot p + 0^2 \cdot (1 - p) = p$.
  - $\mathrm{Var}(X) = E[X^2] - (E[X])^2 = p - p^2 = p(1 - p)$.
  *(Notice $\mathrm{Var}(X)$ is maximized at $p = 0.5$, where uncertainty is highest, and equals $0$ at $p = 0$ or $1$.)*
- **MGF:** $M_X(t) = E[e^{tX}] = (1 - p) + p e^t$ for all $t \in \mathbb{R}$.
- **Role:** The atomic building block for indicator variables, Binomial, Geometric, and Negative Binomial distributions.

### Solved Example 1: Single Network Packet
A wireless link delivers a packet intact with probability $p = 0.92$. Let $X = 1$ if delivered, $0$ if dropped. Then $X \sim \mathrm{Bernoulli}(0.92)$ with $P(X = 0) = 0.08$, $E[X] = 0.92$, $\mathrm{Var}(X) = (0.92)(0.08) = 0.0736$, and $\mathrm{SD}(X) = \sqrt{0.0736} \approx 0.2713$.

## 4.2 Binomial Distribution: $\mathrm{Bin}(n, p)$

- **Definition / Story:** The total number of successes $X$ in a fixed number $n$ of independent Bernoulli trials, each with success probability $p$.
- **BINS Conditions (check all four before using!):**
  1. **B**inary: Each trial has two outcomes (success / failure).
  2. **I**ndependent: Trial outcomes do not affect one another.
  3. **N**umber fixed: Total trials $n$ is fixed in advance.
  4. **S**ame probability: Success probability $p$ is constant across trials.
- **PMF (derivation):** Support is $\mathcal{X} = \{0, 1, \ldots, n\}$. Any *specific* sequence with $k$ successes and $n - k$ failures has probability $p^k(1-p)^{n-k}$ by independence. There are $\binom{n}{k}$ distinct ways to choose which $k$ trials succeed:
  $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \ldots, n.$$
- **Normalization check:** By the Binomial Theorem (Chapter 2), $\sum_{k=0}^{n} \binom{n}{k} p^k (1 - p)^{n-k} = (p + (1 - p))^n = 1^n = 1$.
- **Mean & Variance (derivation via i.i.d. Bernoullis):** Write $X = I_1 + I_2 + \cdots + I_n$, where $I_j \sim \mathrm{Bernoulli}(p)$ are independent.
  - By linearity: $E[X] = \sum_{j=1}^{n} E[I_j] = np$.
  - By independence (additivity of variance, proved in Ch. 6): $\mathrm{Var}(X) = \sum_{j=1}^{n} \mathrm{Var}(I_j) = np(1 - p)$.
- **MGF:** $M_X(t) = \prod_{j=1}^{n} M_{I_j}(t) = (1 - p + p e^t)^n$ for all $t \in \mathbb{R}$.
- **Key Property (Additivity):** If $X \sim \mathrm{Bin}(n, p)$ and $Y \sim \mathrm{Bin}(m, p)$ are independent with the **same** $p$, then $X + Y \sim \mathrm{Bin}(n + m, p)$ (clear both from the story and from multiplying MGFs).
- **When to use it:** Fixed count of independent binary trials (or sampling **with** replacement from a finite population).

### Solved Example 2: Failing Server Requests
Each incoming request fails independently with probability $p = 0.15$. Out of $n = 12$ requests, find $P(X = 2)$, $P(X \le 2)$, $E[X]$, and $\mathrm{SD}(X)$.
1. $X \sim \mathrm{Bin}(12, 0.15)$.
2. $P(X = 2) = \binom{12}{2}(0.15)^2(0.85)^{10} = 66(0.0225)(0.85)^{10} \approx 0.2924$.
3. $P(X \le 2) = P(X=0) + P(X=1) + P(X=2) = (0.85)^{12} + 12(0.15)(0.85)^{11} + 66(0.15)^2(0.85)^{10} \approx 0.1422 + 0.3012 + 0.2924 = 0.7358$.
4. $E[X] = 12(0.15) = 1.8$, $\mathrm{Var}(X) = 12(0.15)(0.85) = 1.53$, $\mathrm{SD}(X) = \sqrt{1.53} \approx 1.2369$.

### Solved Example 3: Guessing on a Multiple-Choice Quiz
A student guesses randomly on $n = 20$ questions, each with 4 options ($p = 0.25$). Let $X \sim \mathrm{Bin}(20, 0.25)$ be the number correct.
- $E[X] = 20(0.25) = 5$, $\mathrm{Var}(X) = 20(0.25)(0.75) = 3.75$, $\mathrm{SD}(X) = \sqrt{3.75} \approx 1.9365$.
- $P(X \ge 8) = \sum_{k=8}^{20} \binom{20}{k}(0.25)^k(0.75)^{20-k} \approx 0.1018$ (about 10.2%).

## 4.3 Geometric Distribution: $\mathrm{Geom}(p)$

> **Convention Alert (CRITICAL!):** Textbooks disagree on whether a Geometric random variable counts the *total trials including the first success* or only the *failures strictly before the first success*. Always state which convention you are using!

| Property | **Convention A: Trials until 1st success** ($X$) | **Convention B: Failures before 1st success** ($Y$) |
| :--- | :--- | :--- |
| **Relation** | $X = Y + 1$ | $Y = X - 1$ |
| **Support** | $\{1, 2, 3, \ldots\}$ | $\{0, 1, 2, \ldots\}$ |
| **PMF** | $P(X = x) = (1 - p)^{x - 1} p$ | $P(Y = k) = (1 - p)^k p$ |
| **CDF** | $F_X(x) = 1 - (1 - p)^{\lfloor x \rfloor}$ ($x \ge 1$) | $F_Y(k) = 1 - (1 - p)^{\lfloor k \rfloor + 1}$ ($k \ge 0$) |
| **Survival** | $P(X > x) = (1 - p)^x$ ($x = 0, 1, 2, \ldots$) | $P(Y \ge k) = (1 - p)^k$ ($k = 0, 1, 2, \ldots$) |
| **Mean** | $E[X] = \frac{1}{p}$ | $E[Y] = \frac{1 - p}{p}$ |
| **Variance** | $\mathrm{Var}(X) = \frac{1 - p}{p^2}$ | $\mathrm{Var}(Y) = \frac{1 - p}{p^2}$ |
| **Used by** | Penn State STAT 414 (`Def. 11.1`), Study Hub, B&H "First Success" $\mathrm{FS}(p)$, `scipy.stats.geom(p, loc=0)` | Blitzstein & Hwang $\mathrm{Geom}(p)$, R `dgeom`, `scipy.stats.geom(p, loc=-1)` |

Notice that **variance is identical** under both conventions because shifting by $+1$ leaves variance unchanged. Below we use **Convention A ($X \in \{1, 2, \ldots\}$)** as our primary form (matching existing Study Hub notes and STAT 414).

- **Conditions:** Independent Bernoulli trials with constant $p \in (0, 1)$, continuing until the **first success** occurs (number of trials is random, not fixed!).
- **Normalization check:** Let $q = 1 - p$. Since $|q| < 1$, $\sum_{x=1}^{\infty} q^{x-1} p = p \cdot \frac{1}{1 - q} = \frac{p}{p} = 1$.
- **Mean (derivation via first-step analysis):** Condition on the first trial:
  - With probability $p$, trial 1 succeeds, so $X = 1$.
  - With probability $q = 1 - p$, trial 1 fails, and by independence the remaining process starts fresh, taking $1 + E[X]$ expected total trials.
  $$E[X] = p(1) + q(1 + E[X]) = 1 + qE[X] \implies (1 - q)E[X] = 1 \implies E[X] = \frac{1}{p}.$$
  *(Calculus check: Differentiating $\sum_{x=0}^{\infty} q^x = \frac{1}{1-q}$ gives $\sum_{x=1}^{\infty} x q^{x-1} = \frac{1}{(1-q)^2} = \frac{1}{p^2}$; multiplying by $p$ gives $E[X] = \frac{1}{p}$.)*
- **Variance (derivation):** Differentiate once more: $\sum_{x=2}^{\infty} x(x-1) q^{x-2} = \frac{2}{(1-q)^3} = \frac{2}{p^3}$. Multiply by $pq$:
  $$E[X(X - 1)] = \sum_{x=2}^{\infty} x(x - 1) q^{x - 1} p = \frac{2q}{p^2}.$$
  Then $E[X^2] = E[X(X-1)] + E[X] = \frac{2q}{p^2} + \frac{1}{p} = \frac{2 - p}{p^2}$, so:
  $$\mathrm{Var}(X) = E[X^2] - (E[X])^2 = \frac{2 - p}{p^2} - \frac{1}{p^2} = \frac{1 - p}{p^2}.$$
- **MGF (Convention A):** $M_X(t) = \sum_{x=1}^{\infty} e^{tx} q^{x-1} p = p e^t \sum_{k=0}^{\infty} (q e^t)^k = \frac{p e^t}{1 - (1 - p)e^t}$ for $(1 - p)e^t < 1$.

### Key Property: Memorylessness (Proof!)
For any integers $s, t \ge 0$ (under Convention A):
$$P(X > s + t \mid X > s) = \frac{P(X > s + t \cap X > s)}{P(X > s)} = \frac{P(X > s + t)}{P(X > s)} = \frac{(1 - p)^{s + t}}{(1 - p)^s} = (1 - p)^t = P(X > t).$$
*Meaning:* Having already failed $s$ times in a row gives you **zero** progress toward the next success (no "due for a win" effect). In fact, the Geometric distribution is the **unique** discrete distribution on $\{1, 2, \ldots\}$ with the memoryless property.

### Solved Example 4: Rolling a Die Until the First 6 (Both Conventions)
Roll a fair die ($p = 1/6$, $q = 5/6$) until the first 6 appears.
- **Convention A ($X$ = total rolls):** $P(X = 4) = (5/6)^3(1/6) = \frac{125}{1296} \approx 0.0965$, $E[X] = 6$.
- **Convention B ($Y$ = non-6 rolls before first 6):** $P(Y = 3) = (5/6)^3(1/6) = \frac{125}{1296} \approx 0.0965$, $E[Y] = \frac{5/6}{1/6} = 5$.
- **Variance (both):** $\mathrm{Var} = \frac{5/6}{1/36} = 30$, $\mathrm{SD} = \sqrt{30} \approx 5.4772$.

### Solved Example 5: Memorylessness in Software Testing
A test run triggers a flaky bug independently with probability $p = 0.1$ per run. Suppose the first 10 runs pass without triggering the bug. What is the probability it takes *more than 15 total runs* to see the bug?
$$P(X > 15 \mid X > 10) = P(X > 5) = (0.9)^5 = 0.59049 \quad (59.0\%).$$

## 4.4 Negative Binomial Distribution: $\mathrm{NegBin}(r, p)$ (Concise)

- **Definition / Story (Convention A, STAT 414 `Def. 11.2`):** The number of independent Bernoulli($p$) trials $X$ needed to achieve the **$r$-th success** (integer $r \ge 1$). When $r = 1$, this reduces to $\mathrm{Geom}(p)$.
  - *(Convention B: Some texts, including B&H and R `dnbinom`, define $Y = X - r \in \{0, 1, 2, \ldots\}$ as the number of **failures before** the $r$-th success, with PMF $\binom{y+r-1}{r-1} p^r (1-p)^y$ and mean $r(1-p)/p$.)*
- **PMF (Convention A):** For the $r$-th success to occur *on* trial $x$, the first $x - 1$ trials must contain exactly $r - 1$ successes and $x - r$ failures, followed by a success on trial $x$:
  $$P(X = x) = \binom{x - 1}{r - 1} p^r (1 - p)^{x - r}, \qquad x = r, r + 1, r + 2, \ldots$$
- **Mean & Variance:** Because waiting for $r$ successes is the sum of $r$ independent $\mathrm{Geom}(p)$ waiting times ($X = G_1 + \cdots + G_r$):
  $$E[X] = \frac{r}{p}, \qquad \mathrm{Var}(X) = \frac{r(1 - p)}{p^2}.$$
- **MGF (Convention A):** $M_X(t) = \left(\frac{p e^t}{1 - (1 - p)e^t}\right)^r$ for $(1 - p)e^t < 1$.

### Solved Example 6: Recruiting Qualified Candidates
Each applicant independently passes a technical bar with probability $p = 0.20$. Find the probability that $X = 10$ interviews are needed to hire $r = 3$ engineers.
$$P(X = 10) = \binom{10 - 1}{3 - 1}(0.20)^3(0.80)^{10 - 3} = \binom{9}{2}(0.008)(0.80)^7 = 36(0.008)(0.2097152) \approx 0.0604.$$
Expected interviews: $E[X] = 3/0.20 = 15$; $\mathrm{Var}(X) = 3(0.80)/0.04 = 60$; $\mathrm{SD}(X) = \sqrt{60} \approx 7.7460$.

## 4.5 Hypergeometric Distribution: $\mathrm{HyperGeom}(N, K, n)$

- **Definition / Story:** A finite population of $N$ items contains $K$ "successes" (e.g., defective chips, red marbles) and $N - K$ "failures." Draw a sample of size $n$ **without replacement** uniformly at random. Let $X$ be the number of successes in the sample.
- **Conditions:** Finite population $N$, binary labels, fixed sample size $n$, **without replacement** (draws are *dependent*!).
- **PMF:**
  $$P(X = k) = \frac{\binom{K}{k}\binom{N - K}{n - k}}{\binom{N}{n}}, \qquad \max(0, n - (N - K)) \le k \le \min(n, K).$$
  *(Normalization follows directly from Vandermonde's identity in Chapter 2!)*
- **Mean (derivation via indicator RVs):** Write $X = I_1 + \cdots + I_n$, where $I_j = 1$ if the $j$-th drawn item is a success. By symmetry, $P(I_j = 1) = K/N$ for *every* $j$ (even though indicators are dependent!). By linearity of expectation:
  $$E[X] = n\frac{K}{N} = np, \qquad \text{where } p = \frac{K}{N}.$$
- **Variance (with Finite Population Correction, FPC):**
  $$\mathrm{Var}(X) = n\frac{K}{N}\left(1 - \frac{K}{N}\right)\underbrace{\frac{N - n}{N - 1}}_{\text{FPC}}.$$
  Notice the FPC $\frac{N - n}{N - 1} \le 1$ (strictly $< 1$ for $n > 1$): sampling without replacement produces *smaller* variance than Binomial sampling because each draw reveals information about the remaining finite pool. When $n = N$, $\mathrm{FPC} = 0$ (you inspect the whole population, so $X = K$ deterministically!).
- **Binomial Approximation:** When the population is much larger than the sample (common rule of thumb: $n/N \le 0.05$), $\mathrm{FPC} \to 1$ and $\mathrm{HyperGeom}(N, K, n) \approx \mathrm{Bin}(n, K/N)$.

### Solved Example 7: Quality Control Sampling (vs. Binomial)
A batch of $N = 50$ microchips has $K = 6$ defective chips ($p = 6/50 = 0.12$). Inspect $n = 5$ chips **without replacement**. Compare Hypergeometric to $\mathrm{Bin}(5, 0.12)$:
- Exact $P(X = 2) = \frac{\binom{6}{2}\binom{44}{3}}{\binom{50}{5}} = \frac{15 \times 13{,}244}{2{,}118{,}760} \approx 0.0938$ (Binomial gives $\binom{5}{2}(0.12)^2(0.88)^3 \approx 0.0981$).
- Exact $P(X = 0) = \frac{\binom{44}{5}}{\binom{50}{5}} \approx 0.5126$ (Binomial gives $0.88^5 \approx 0.5277$).
- $E[X] = 5(0.12) = 0.6$ (same for both!).
- $\mathrm{Var}_H(X) = 5(0.12)(0.88)\frac{45}{49} = 0.528(0.9184) \approx 0.4849$ (vs Binomial $\mathrm{Var}_B = 0.528$).
Because $n/N = 5/50 = 0.10 > 0.05$, the difference is noticeable (about 8% smaller variance).

## 4.6 Poisson Distribution: $\mathrm{Pois}(\lambda)$

- **Definition / Story:** The count $X$ of rare, independent events occurring in a fixed interval of time, space, or volume when events occur at a constant average rate $\lambda > 0$ (and simultaneous events have negligible probability). Examples: HTTP requests per second, typos per page, radioactive decays per minute.
- **PMF:**
  $$P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}, \qquad k = 0, 1, 2, \ldots$$
- **Normalization check:** Using the Maclaurin series $e^\lambda = \sum_{k=0}^{\infty} \frac{\lambda^k}{k!}$:
  $$\sum_{k=0}^{\infty} \frac{e^{-\lambda}\lambda^k}{k!} = e^{-\lambda} \cdot e^{\lambda} = 1.$$
- **Mean & Variance (derivation):**
  - Mean (re-index $j = k - 1$):
    $$E[X] = \sum_{k=1}^{\infty} k \frac{e^{-\lambda}\lambda^k}{k!} = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \frac{\lambda^{k-1}}{(k-1)!} = \lambda e^{-\lambda} e^{\lambda} = \lambda.$$
  - Second factorial moment (re-index $j = k - 2$):
    $$E[X(X - 1)] = \sum_{k=2}^{\infty} k(k - 1) \frac{e^{-\lambda}\lambda^k}{k!} = \lambda^2 e^{-\lambda} \sum_{k=2}^{\infty} \frac{\lambda^{k-2}}{(k-2)!} = \lambda^2.$$
  - Variance: $E[X^2] = E[X(X-1)] + E[X] = \lambda^2 + \lambda$, so:
    $$\mathrm{Var}(X) = (\lambda^2 + \lambda) - \lambda^2 = \lambda.$$
  *(Hallmark signature: a Poisson RV has **mean = variance = $\lambda$**!)*
- **MGF:** $M_X(t) = \sum_{k=0}^{\infty} e^{tk} \frac{e^{-\lambda}\lambda^k}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \frac{(\lambda e^t)^k}{k!} = e^{\lambda(e^t - 1)}$ for all $t \in \mathbb{R}$.
- **Key Property (Additivity & Interval Scaling):**
  - If $X \sim \mathrm{Pois}(\lambda_1)$ and $Y \sim \mathrm{Pois}(\lambda_2)$ are independent, then $X + Y \sim \mathrm{Pois}(\lambda_1 + \lambda_2)$ (check by multiplying MGFs!).
  - If events arrive at rate $r$ per unit time, then over an interval of length $t$, the count follows $\mathrm{Pois}(\lambda = rt)$.

### Derivation: Poisson Limit of the Binomial Distribution
Fix $\lambda > 0$ and let $X_n \sim \mathrm{Bin}(n, p_n)$ with $p_n = \lambda/n$ (so $np_n = \lambda$ stays constant as $n \to \infty$):
$$P(X_n = k) = \frac{n(n-1)\cdots(n-k+1)}{k!} \left(\frac{\lambda}{n}\right)^k \left(1 - \frac{\lambda}{n}\right)^{n - k}$$
$$= \frac{\lambda^k}{k!} \underbrace{\left(\frac{n}{n}\cdot\frac{n-1}{n}\cdots\frac{n-k+1}{n}\right)}_{\to\, 1} \underbrace{\left(1 - \frac{\lambda}{n}\right)^n}_{\to\, e^{-\lambda}} \underbrace{\left(1 - \frac{\lambda}{n}\right)^{-k}}_{\to\, 1} \;\longrightarrow\; \frac{e^{-\lambda}\lambda^k}{k!}. \quad \square$$

**Practical rule of thumb for Poisson approximation to $\mathrm{Bin}(n, p)$:** Use $\lambda = np$ when $n$ is large and $p$ is small (commonly $n \ge 20$ and $p \le 0.05$, or stricter $n \ge 100$ and $np \le 10$).

### Solved Example 8: Web Server Traffic
A server receives requests as a Poisson process at mean rate $r = 4$ requests/second.
1. **In 1 second ($\lambda = 4$):**
   - $P(X = 0) = e^{-4} \approx 0.0183$.
   - $P(X = 3) = \frac{e^{-4} 4^3}{3!} = \frac{64 e^{-4}}{6} \approx 0.1954$.
   - $P(X \ge 2) = 1 - P(X=0) - P(X=1) = 1 - e^{-4}(1 + 4) = 1 - 5e^{-4} \approx 0.9084$.
2. **In 2 seconds ($\lambda = 4 \times 2 = 8$):**
   - $P(Y = 5) = \frac{e^{-8} 8^5}{5!} = \frac{32{,}768 e^{-8}}{120} \approx 0.0916$.

### Solved Example 9: Poisson Approximation to Binomial (Defective Bulbs)
Matching Penn State STAT 414 (`Ex. 12.3`), suppose $5\%$ of bulbs are defective ($p = 0.05$) and we inspect $n = 100$ bulbs independently. Find $P(X \le 3)$.
Set $\lambda = np = 100(0.05) = 5$:

| $k$ | Exact $\mathrm{Bin}(100, 0.05)$ | Approx $\mathrm{Pois}(5)$ |
| :---: | :---: | :---: |
| 0 | 0.005921 | 0.006738 |
| 1 | 0.031161 | 0.033690 |
| 2 | 0.081182 | 0.084224 |
| 3 | 0.139576 | 0.140374 |
| **Sum $P(X \le 3)$** | **0.257839** | **0.265026** |

The absolute error is $0.007187$ (only $0.72$ percentage points)!

## 4.7 Master Comparison Table & How to Distinguish Similar Distributions

| Distribution | Support | Random Quantity | Replacement / Independence | $E[X]$ | $\mathrm{Var}(X)$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| $\mathrm{Bernoulli}(p)$ | $\{0, 1\}$ | 1 trial outcome | Single trial | $p$ | $p(1-p)$ |
| $\mathrm{Bin}(n, p)$ | $\{0, \ldots, n\}$ | # successes in fixed $n$ | Indep. / with replacement | $np$ | $np(1-p)$ |
| $\mathrm{Geom}(p)$ (Conv. A) | $\{1, 2, \ldots\}$ | Trials to 1st success | Indep. trials, random $n$ | $1/p$ | $(1-p)/p^2$ |
| $\mathrm{NegBin}(r, p)$ (Conv. A) | $\{r, r+1, \ldots\}$ | Trials to $r$-th success | Indep. trials, random $n$ | $r/p$ | $r(1-p)/p^2$ |
| $\mathrm{HyperGeom}(N, K, n)$ | bounded subset | # successes in sample $n$ | **Without** replacement | $nK/N$ | $n\frac{K}{N}(1-\frac{K}{N})\frac{N-n}{N-1}$ |
| $\mathrm{Pois}(\lambda)$ | $\{0, 1, 2, \ldots\}$ | # events in fixed interval | Indep. rare arrivals, no fixed $n$ | $\lambda$ | $\lambda$ |

### How to Pick the Right Distribution (Diagnostic Pairs)
1. **Binomial vs. Hypergeometric:** Both count successes in a fixed sample of size $n$. Ask: *Is sampling with replacement (or from an effectively infinite population, $n/N \le 0.05$)?* Yes $\to$ Binomial. No (finite $N$, no replacement) $\to$ Hypergeometric.
2. **Binomial vs. Poisson:** Both count occurrences. Ask: *Is there a clear fixed maximum $n$ with moderate $p$?* Yes $\to$ Binomial. *Are events arriving continuously in time/space (no natural $n$), or is $n$ huge and $p$ tiny?* Yes $\to$ Poisson.
3. **Binomial vs. Geometric / Negative Binomial:** Ask: *What is fixed?* Fixed **trials $n$** (random successes) $\to$ Binomial. Fixed **target successes** ($1$ or $r$; random trials) $\to$ Geometric ($r=1$) or Negative Binomial ($r \ge 1$).
4. **Geometric Convention Check:** Before plugging numbers into a problem, ask whether it asks for "number of *attempts* until success" ($1, 2, \ldots$) or "number of *failures* before success" ($0, 1, \ldots$).

## 4.8 Common Mistakes & Pitfalls

1. **Forgetting to adjust $\lambda$ when interval length changes:** If rate is 4 per minute, over 3 minutes use $\lambda = 12$, not $4$.
2. **Mixing Geometric conventions** (using mean $1/p$ with PMF $(1-p)^k p$).
3. **Applying Binomial when sampling a large fraction of a small lot without replacement** (ignores the FPC).
4. **Using Poisson when events cluster or burst** (violates independence; look for variance $\gg$ mean, called overdispersion).

## 4.9 Quick Self-Check Questions

1. A count dataset has sample mean $5.2$ and sample variance $2.6$. Is Poisson a good model?
   - *Answer:* Probably not. Poisson requires mean $\approx$ variance; here variance is half the mean (underdispersed, closer to Binomial with $p = 0.5, n \approx 10$).
2. Under Convention B (failures before 1st success), what is $E[Y]$ for a fair coin ($p = 0.5$)?
   - *Answer:* $E[Y] = (1 - 0.5)/0.5 = 1$ failure on average (and $E[X] = 1/0.5 = 2$ total tosses).
3. If $X \sim \mathrm{Pois}(2)$ and $Y \sim \mathrm{Pois}(5)$ are independent, what is the distribution and variance of $X + Y$?
   - *Answer:* $\mathrm{Pois}(7)$, with variance $7$.
