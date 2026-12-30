# Chapter 3: Random Variables, Expectation, and Moments

> **Prerequisites:** Chapter 1 (axioms, conditional probability), single-variable calculus (derivatives, definite and improper integrals, series).
> **Primary Alignment:** Penn State STAT 414 (Lessons 07, 08, 09, 14); MIT 18.05 (Classes 4, 5a, 6a); Blitzstein & Hwang (Chapters 3, 4, 6, 10).

## 3.1 What Is a Random Variable?

A **random variable (RV)** is a function $X : S \to \mathbb{R}$ that assigns a real number to every outcome $\omega$ in the sample space $S$. Despite its name, a random variable is neither purely "random" nor an algebraic variable: it is a deterministic numerical measurement of a random outcome.

*Convention:* Capital letters ($X, Y, Z$) denote random variables; lowercase letters ($x, y, z$) denote specific numerical values they can take. We write $\{X \le x\}$ as shorthand for $\{\omega \in S : X(\omega) \le x\}$.

Two major families dominate introductory probability:
1. **Discrete RVs:** Possible values (the **support** $\mathcal{X}$) form a finite or countably infinite set (for example, number of heads, packet drops, defects).
2. **Continuous RVs:** Possible values fill one or more intervals of $\mathbb{R}$, and probability is described by a density curve (for example, waiting time, temperature, voltage noise).

*(Mixed RVs also exist, such as an insurance claim that equals $0$ with positive probability and is continuous when positive.)*

## 3.2 PMF (Discrete) and PDF (Continuous)

### Probability Mass Function (PMF) for Discrete RVs
The PMF of a discrete RV $X$ is:
$$p_X(x) = P(X = x).$$
A function $p(x)$ is a valid PMF if and only if:
1. $p(x) \ge 0$ for all $x \in \mathbb{R}$ (and $p(x) = 0$ outside the countable support $\mathcal{X}$).
2. $\sum_{x \in \mathcal{X}} p(x) = 1$.

For any subset $B \subseteq \mathbb{R}$, $P(X \in B) = \sum_{x \in B \cap \mathcal{X}} p_X(x)$.

### Probability Density Function (PDF) for Continuous RVs
A continuous RV $X$ has a **probability density function** $f_X(x)$ such that for every interval $[a, b]$:
$$P(a \le X \le b) = \int_{a}^{b} f_X(x)\,dx.$$
A function $f(x)$ is a valid PDF if and only if:
1. $f(x) \ge 0$ for all $x \in \mathbb{R}$.
2. $\int_{-\infty}^{\infty} f(x)\,dx = 1$.

### Two Essential Facts About PDFs (Frequent Exam Traps!)

1. **Why $P(X = c) = 0$ for every single point $c$:**
   By continuity of probability (or squeezing the interval):
   $$P(X = c) = \lim_{\varepsilon \to 0^+} P(c - \varepsilon \le X \le c + \varepsilon) = \lim_{\varepsilon \to 0^+} \int_{c - \varepsilon}^{c + \varepsilon} f_X(x)\,dx = 0.$$
   *Key intuition:* Zero probability does **not** mean "impossible" on a continuous space! When a spinner lands somewhere in $[0, 1)$, it *must* hit one exact point, yet each individual point carries zero width and zero area. As a direct consequence, strict and non-strict inequalities match:
   $$P(a \le X \le b) = P(a < X \le b) = P(a \le X < b) = P(a < X < b).$$

2. **Why $f_X(x)$ CAN exceed $1$:**
   $f_X(x)$ is probability **per unit length** (density), not a probability! For a very small interval of width $dx$, $P(x \le X \le x + dx) \approx f_X(x)\,dx$. As long as $f_X(x)$ stays non-negative and the **total area** equals $1$, the height $f_X(x)$ can be arbitrarily large (for example, Uniform on $[0, 0.2]$ has constant height $f(x) = 5$!).

## 3.3 Cumulative Distribution Function (CDF) and Quantiles

The **CDF** applies uniformly to *all* random variables (discrete, continuous, or mixed):
$$F_X(x) = P(X \le x), \qquad x \in \mathbb{R}.$$

### Theorem 3.1: Four Defining Properties of Any CDF
1. **Non-decreasing:** If $x_1 \le x_2$, then $F_X(x_1) \le F_X(x_2)$.
   *Proof:* $\{X \le x_1\} \subseteq \{X \le x_2\}$, so monotonicity (Theorem 1.5) gives $P(X \le x_1) \le P(X \le x_2)$.
2. **Limits at infinity:** $\lim_{x \to -\infty} F_X(x) = 0$ and $\lim_{x \to +\infty} F_X(x) = 1$.
   *Proof sketch:* As $x \to -\infty$, the nested events $\{X \le x\}$ shrink to $\emptyset$; as $x \to +\infty$, they grow to $S$. By continuity of probability (a consequence of Axiom 3), the limits are $P(\emptyset) = 0$ and $P(S) = 1$.
3. **Right-continuity:** $\lim_{h \to 0^+} F_X(x + h) = F_X(x)$ for every $x \in \mathbb{R}$.
   *Proof sketch:* The nested events $\{X \le x + 1/n\}$ decrease to $\bigcap_{n=1}^\infty \{X \le x + 1/n\} = \{X \le x\}$, so their probabilities converge to $P(X \le x) = F_X(x)$.
4. **Interval probability:** For $a < b$, $P(a < X \le b) = F_X(b) - F_X(a)$.
   *Proof:* $\{X \le b\} = \{X \le a\} \cup \{a < X \le b\}$ is a disjoint union, so finite additivity gives $F_X(b) = F_X(a) + P(a < X \le b)$.

*Discrete vs Continuous CDF shape:*
- For a **discrete RV**, $F_X(x)$ is a right-continuous **step function** with jump height $P(X = x) = F_X(x) - F_X(x^-)$ at each support point $x$.
- For a **continuous RV**, $F_X(x) = \int_{-\infty}^{x} f_X(t)\,dt$ is continuous everywhere, and by the Fundamental Theorem of Calculus, $f_X(x) = F_X'(x)$ wherever $F_X$ is differentiable.

### Quantiles and Median
For $q \in (0, 1)$, the **$q$-th quantile** (or $100q$-th percentile) of a continuous RV with strictly increasing CDF is the unique value $x_q$ satisfying $F_X(x_q) = q$. The **median** is $x_{0.5}$ (where $50\%$ of probability mass lies at or below it).

## 3.4 Expectation and LOTUS

The **expected value (mean)** $\mu = E[X]$ is the probability-weighted center of mass of $X$:
- **Discrete:** $E[X] = \sum_{x \in \mathcal{X}} x\,p_X(x)$, provided $\sum_{x} |x|\,p_X(x) < \infty$.
- **Continuous:** $E[X] = \int_{-\infty}^{\infty} x\,f_X(x)\,dx$, provided $\int_{-\infty}^{\infty} |x|\,f_X(x)\,dx < \infty$.

*(Existence caveat: If $\sum |x|p(x) = \infty$ or $\int |x|f(x)\,dx = \infty$, the expectation does not exist! Famous examples are the St. Petersburg paradox and the Cauchy distribution $f(x) = \frac{1}{\pi(1+x^2)}$, whose tails are too heavy for $E[X]$ to converge.)*

### Theorem 3.2: Law of the Unconscious Statistician (LOTUS)
To find $E[g(X)]$ for a function $g : \mathbb{R} \to \mathbb{R}$, you do **not** need to derive the distribution of $Y = g(X)$ first:
$$E[g(X)] = \begin{cases} \sum_{x \in \mathcal{X}} g(x)\,p_X(x) & \text{(discrete)}, \\[4pt] \int_{-\infty}^{\infty} g(x)\,f_X(x)\,dx & \text{(continuous)}, \end{cases}$$
assuming absolute convergence ($\sum |g(x)|p_X(x) < \infty$ or $\int |g(x)|f_X(x)\,dx < \infty$).

*Proof (discrete case):* Group all $x \in \mathcal{X}$ sharing the same output value $y = g(x)$:
$$E[g(X)] = \sum_{y} y\,P(g(X) = y) = \sum_{y} y \sum_{x : g(x) = y} p_X(x) = \sum_{y} \sum_{x : g(x) = y} g(x)\,p_X(x) = \sum_{x \in \mathcal{X}} g(x)\,p_X(x). \quad \square$$

### Theorem 3.3: Linearity of Expectation (No Independence Required!)
For any random variables $X, Y$ with finite expectations and any constants $a, b, c \in \mathbb{R}$:
$$E[aX + bY + c] = aE[X] + bE[Y] + c.$$
By induction, $E\left[\sum_{i=1}^{n} a_i X_i\right] = \sum_{i=1}^{n} a_i E[X_i]$.

*Proof (discrete case with joint PMF $p(x, y)$):*
$$E[aX + bY + c] = \sum_{x}\sum_{y} (ax + by + c)\,p(x, y) = a\sum_{x} x\underbrace{\sum_{y} p(x,y)}_{p_X(x)} + b\sum_{y} y\underbrace{\sum_{x} p(x,y)}_{p_Y(y)} + c\underbrace{\sum_{x}\sum_{y} p(x,y)}_{1} = aE[X] + bE[Y] + c. \quad \square$$

**This holds even when $X$ and $Y$ are strongly dependent!**

### Indicator Random Variables (Fundamental Bridge)
For any event $A$, its **indicator random variable** is $I_A = 1$ if $A$ occurs and $0$ otherwise. Then:
$$E[I_A] = 1 \cdot P(A) + 0 \cdot P(A^c) = P(A).$$
Writing a complicated count as a sum of indicators $X = I_1 + I_2 + \cdots + I_n$ lets you compute $E[X] = \sum P(A_i)$ effortlessly without knowing the PMF of $X$!

## 3.5 Variance and Standard Deviation

Expectation locates the center; **variance** measures spread around the mean $\mu = E[X]$:
$$\mathrm{Var}(X) = \sigma^2 = E[(X - \mu)^2].$$
Because variance is in *squared units*, we take its square root for the **standard deviation**:
$$\mathrm{SD}(X) = \sigma = \sqrt{\mathrm{Var}(X)}.$$

### Theorem 3.4: Shortcut Formula for Variance
$$\mathrm{Var}(X) = E[X^2] - (E[X])^2.$$
*Proof:* Expand the square and apply linearity of expectation (remembering $\mu = E[X]$ is a constant):
$$\mathrm{Var}(X) = E[X^2 - 2\mu X + \mu^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2 = E[X^2] - \mu^2. \quad \square$$

*(Numerical caution: When $\mu$ is huge relative to $\sigma$, subtracting two nearly equal numbers $E[X^2] - \mu^2$ can suffer catastrophic cancellation in floating-point arithmetic; in code, prefer centered formulas.)*

### Theorem 3.5: Affine Scaling of Variance
For any constants $a, b \in \mathbb{R}$:
$$\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X), \qquad \mathrm{SD}(aX + b) = |a|\,\mathrm{SD}(X).$$
*Proof:* Let $\mu_Y = E[aX + b] = a\mu + b$. Then $(Y - \mu_Y)^2 = ((aX + b) - (a\mu + b))^2 = a^2(X - \mu)^2$. Taking expectations gives $E[(Y - \mu_Y)^2] = a^2 E[(X - \mu)^2] = a^2\mathrm{Var}(X)$. $\square$

*Shift invariance:* Adding a constant $b$ shifts the entire distribution rigidly, so spread does not change. Also, $\mathrm{Var}(X) \ge 0$ always, and $\mathrm{Var}(X) = 0 \iff P(X = \mu) = 1$ (degenerate constant RV).

*Crucial reminder:* Unlike expectation, $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ does **not** hold in general! We will prove in Chapter 6 that $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y)$.

## 3.6 Markov's and Chebyshev's Inequalities

Even when you do *not* know the exact distribution of $X$, you can still bound tail probabilities using only its mean (and variance).

### Theorem 3.6: Markov's Inequality
If $X$ is a **non-negative** random variable ($P(X \ge 0) = 1$) with finite mean $E[X]$, then for every $a > 0$:
$$P(X \ge a) \le \frac{E[X]}{a}.$$
*Proof:* Consider the indicator $I = I_{\{X \ge a\}}$. Since $X \ge 0$:
- If $X < a$, then $aI = 0 \le X$.
- If $X \ge a$, then $aI = a \le X$.
So $aI \le X$ always holds. Taking expectations gives $a\,E[I] \le E[X]$, i.e., $a\,P(X \ge a) \le E[X]$. Divide by $a > 0$. $\square$

### Theorem 3.7: Chebyshev's Inequality
For *any* random variable $X$ with finite mean $\mu$ and finite variance $\sigma^2$, and every $c > 0$:
$$P(|X - \mu| \ge c) \le \frac{\sigma^2}{c^2}.$$
Setting $c = k\sigma$ (for $k > 0$ and $\sigma > 0$) gives the famous dimensionless form:
$$P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}, \qquad P(|X - \mu| < k\sigma) \ge 1 - \frac{1}{k^2}.$$
*Proof:* Apply Markov's inequality to the non-negative RV $Y = (X - \mu)^2$ with threshold $a = c^2 > 0$:
$$P(|X - \mu| \ge c) = P\big((X - \mu)^2 \ge c^2\big) \le \frac{E[(X - \mu)^2]}{c^2} = \frac{\sigma^2}{c^2}. \quad \square$$

Chebyshev says **at least** $75\%$ of *any* finite-variance distribution lies within $2\sigma$ of $\mu$ ($1 - 1/4$), and at least $88.9\%$ within $3\sigma$ ($1 - 1/9$). It is completely distribution-free (though much looser than the Normal rule 95.4% / 99.7%).

## 3.7 Moments and Moment Generating Functions (MGFs)

- **$r$-th raw moment:** $m_r = E[X^r]$ (so $m_1 = \mu$, $m_2 = E[X^2]$).
- **$r$-th central moment:** $\mu_r = E[(X - \mu)^r]$ (so $\mu_2 = \sigma^2$).
  - Normalized 3rd central moment $E[(X-\mu)^3]/\sigma^3$ is **skewness** (asymmetry).
  - Normalized 4th central moment $E[(X-\mu)^4]/\sigma^4$ is **kurtosis** (tail heaviness; $3$ for Normal).

**Definition (MGF):** The **moment generating function** of $X$ is
$$M_X(t) = E[e^{tX}],$$
provided this expectation is **finite on an open interval $(-h, h)$ containing $0$** for some $h > 0$. (Merely noting $M_X(0) = E[1] = 1$ is not enough.)

### Key Properties of MGFs
1. **Generating moments:** Expanding $e^{tX} = \sum_{r=0}^{\infty} \frac{t^r X^r}{r!}$ and differentiating under expectation (valid on $(-h, h)$) yields:
   $$M_X^{(r)}(0) = E[X^r] \qquad (r = 1, 2, 3, \ldots).$$
   In particular, $E[X] = M_X'(0)$ and $E[X^2] = M_X''(0)$, so $\mathrm{Var}(X) = M_X''(0) - (M_X'(0))^2$.
2. **Linear transformation:** $M_{aX + b}(t) = E[e^{t(aX + b)}] = e^{bt} E[e^{(at)X}] = e^{bt} M_X(at)$.
3. **Sums of independent RVs:** If $X$ and $Y$ are independent, then $e^{tX}$ and $e^{tY}$ are independent, so:
   $$M_{X+Y}(t) = E[e^{tX} e^{tY}] = E[e^{tX}]\,E[e^{tY}] = M_X(t)\,M_Y(t).$$
4. **Uniqueness theorem (stated without proof):** If $M_X(t) = M_Y(t) < \infty$ for all $t \in (-h, h)$ with $h > 0$, then $X$ and $Y$ have the **exact same distribution** (same CDF). This makes MGFs a powerful tool for proving facts like "the sum of independent Poissons is Poisson."

## 3.8 Solved Numerical Examples

### Solved Example 1: Discrete PMF, CDF, Mean, and Variance
Let $X$ have support $\{0, 1, 2, 3, 4\}$ with PMF $p(0)=0.1, p(1)=0.2, p(2)=0.4, p(3)=0.2, p(4)=0.1$.
1. **Validity:** All $p(x) \ge 0$ and $\sum p(x) = 0.1 + 0.2 + 0.4 + 0.2 + 0.1 = 1$.
2. **CDF:** $F(x) = 0$ ($x<0$), $0.1$ ($0 \le x < 1$), $0.3$ ($1 \le x < 2$), $0.7$ ($2 \le x < 3$), $0.9$ ($3 \le x < 4$), $1.0$ ($x \ge 4$).
3. **Expectation:** $E[X] = 0(0.1) + 1(0.2) + 2(0.4) + 3(0.2) + 4(0.1) = 2.0$.
4. **Second moment:** $E[X^2] = 0(0.1) + 1(0.2) + 4(0.4) + 9(0.2) + 16(0.1) = 5.2 = \frac{26}{5}$.
5. **Variance & SD:** $\mathrm{Var}(X) = 5.2 - 2^2 = 1.2 = \frac{6}{5}$, so $\mathrm{SD}(X) = \sqrt{1.2} \approx 1.0954$.

### Solved Example 2: Continuous PDF, CDF, Median, Mean, and Variance
Let $f(x) = c x^2$ for $0 \le x \le 2$, and $0$ otherwise.
1. **Find $c$:** $\int_0^2 c x^2\,dx = c\left[\frac{x^3}{3}\right]_0^2 = \frac{8c}{3} = 1 \implies c = \frac{3}{8}$.
2. **CDF:** For $0 \le x \le 2$, $F(x) = \int_0^x \frac{3}{8}t^2\,dt = \frac{x^3}{8}$ (with $F(x)=0$ for $x<0$, $1$ for $x>2$).
3. **Interval probability:** $P(0.5 \le X \le 1.5) = F(1.5) - F(0.5) = \frac{(3/2)^3 - (1/2)^3}{8} = \frac{27/8 - 1/8}{8} = \frac{26}{64} = \frac{13}{32} = 0.40625$.
4. **Median:** Set $F(m) = m^3/8 = 0.5 \implies m^3 = 4 \implies m = 4^{1/3} = 2^{2/3} \approx 1.5874$.
5. **Mean:** $E[X] = \int_0^2 x \cdot \frac{3}{8}x^2\,dx = \frac{3}{8}\left[\frac{x^4}{4}\right]_0^2 = \frac{3}{8}(4) = \frac{3}{2} = 1.5$.
6. **Variance & SD:** $E[X^2] = \int_0^2 \frac{3}{8}x^4\,dx = \frac{3}{8}\left[\frac{32}{5}\right] = \frac{12}{5} = 2.4$. Thus $\mathrm{Var}(X) = 2.4 - 1.5^2 = 0.15$, and $\mathrm{SD}(X) = \sqrt{0.15} \approx 0.3873$.

### Solved Example 3: A Valid PDF Exceeding 1
Let $f(x) = 4x^3$ for $0 \le x \le 1$, and $0$ otherwise.
- At $x = 1$, $f(1) = 4 > 1$, yet $\int_0^1 4x^3\,dx = [x^4]_0^1 = 1$ and $f(x) \ge 0$, so it is a completely valid PDF!
- $P(0.5 \le X \le 1) = 1^4 - (0.5)^4 = \frac{15}{16} = 0.9375$.
- $E[X] = \int_0^1 4x^4\,dx = \frac{4}{5} = 0.8$; $E[X^2] = \int_0^1 4x^5\,dx = \frac{2}{3}$; $\mathrm{Var}(X) = \frac{2}{3} - \frac{16}{25} = \frac{2}{75} \approx 0.0267$.

### Solved Example 4: Indicator Variables (Hat-Check and Coupon Collector)
1. **Hat-Check (Matching) Problem:** $n$ guests leave hats and each receives a uniformly random hat back. Let $X$ be the number of guests receiving their *own* hat. Write $X = \sum_{i=1}^n I_i$, where $I_i = 1$ if guest $i$ gets their own hat. Even though the $I_i$ are dependent, $E[I_i] = P(\text{guest } i \text{ matches}) = \frac{1}{n}$, so by linearity:
   $$E[X] = \sum_{i=1}^n \frac{1}{n} = 1 \quad \text{for every } n \ge 1!$$
2. **Coupon Collector (Fair 6-Sided Die):** How many rolls $T$ on average until all 6 faces have appeared at least once? Let $T_k$ be the additional rolls needed to see a *new* face when $k - 1$ distinct faces have already been seen ($k = 1, \ldots, 6$). On each roll, success probability is $p_k = \frac{7 - k}{6}$, so (using Chapter 4's Geometric mean $1/p_k$) $E[T_k] = \frac{6}{7 - k}$. By linearity:
   $$E[T] = \sum_{k=1}^{6} \frac{6}{7 - k} = 6\left(1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6}\right) = 6 \cdot \frac{49}{20} = \frac{147}{10} = 14.7 \text{ rolls}.$$

### Solved Example 5: Markov vs. Chebyshev Bounds
Server latency $X \ge 0$ (in ms) has unknown distribution with mean $\mu = 50$ ms and standard deviation $\sigma = 10$ ms. Upper-bound $P(X \ge 80)$.
1. **Markov's inequality** (uses only $X \ge 0$ and $\mu = 50$):
   $$P(X \ge 80) \le \frac{50}{80} = 0.625 \quad (62.5\%).$$
2. **Chebyshev's inequality** (also uses $\sigma = 10$; notice $X \ge 80 \implies |X - 50| \ge 30$):
   $$P(X \ge 80) \le P(|X - 50| \ge 30) \le \frac{10^2}{30^2} = \frac{100}{900} = \frac{1}{9} \approx 0.1111 \quad (11.1\%).$$
Adding variance information dramatically tightens the bound.

### Solved Example 6: Finding Mean and Variance from an MGF
Suppose $X$ has MGF $M_X(t) = \frac{1}{1 - t/2} = (1 - t/2)^{-1}$ for $t < 2$. (This is $\mathrm{Exponential}(\lambda = 2)$.)
- $M_X'(t) = \frac{1}{2}(1 - t/2)^{-2} \implies E[X] = M_X'(0) = \frac{1}{2} = 0.5$.
- $M_X''(t) = \frac{1}{2}(1 - t/2)^{-3} \implies E[X^2] = M_X''(0) = \frac{1}{2} = 0.5$.
- $\mathrm{Var}(X) = E[X^2] - (E[X])^2 = 0.5 - 0.25 = 0.25 = \frac{1}{4}$.

## 3.9 Common Mistakes & Pitfalls

1. **Computing $E[g(X)]$ as $g(E[X])$:** False for nonlinear $g$! In general, $E[X^2] \ne (E[X])^2$ (the gap is literally $\mathrm{Var}(X) \ge 0$).
2. **Treating $f_X(x)$ as a probability:** PDFs can exceed $1$; always integrate over an interval.
3. **Forgetting to square $a$ in $\mathrm{Var}(aX + b) = a^2\mathrm{Var}(X)$** (or mistakenly adding $b$ to variance).
4. **Applying Markov to a variable that can take negative values.**
5. **Assuming $M_X(t)$ exists when the integral diverges near $t = 0$** (for example, Cauchy and log-normal distributions have no finite MGF on any $(-h, h)$).

## 3.10 Quick Self-Check Questions

1. If $E[X] = 4$ and $\mathrm{Var}(X) = 9$, find $E[3X - 2]$, $\mathrm{Var}(3X - 2)$, and $E[X^2]$.
   - *Answer:* $E[3X-2] = 10$; $\mathrm{Var}(3X-2) = 9 \times 9 = 81$; $E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 9 + 16 = 25$.
2. For a continuous RV with PDF $f(x)$, what is $P(X = 3)$? What is $P(1 < X < 3) - P(1 \le X \le 3)$?
   - *Answer:* Both equal $0$.
3. Does linearity of expectation $E[X_1 + \cdots + X_n] = \sum E[X_i]$ require the $X_i$ to be independent?
   - *Answer:* No. It holds whenever each $E[X_i]$ exists and is finite.
