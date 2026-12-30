# Chapter 5: Core Continuous Distributions

> **Prerequisites:** Chapter 3 (PDF, CDF, expectation, variance, MGF), Chapter 4 (Poisson distribution & Binomial), single-variable calculus (integration by parts, substitution).
> **Primary Alignment:** Penn State STAT 414 (Lessons 14, 15, 16, 28); MIT 18.05 (Classes 5b, 5c, 5d); Blitzstein & Hwang (Chapter 5).

Continuous random variables assign probability via **area under a density curve** $f(x)$, with $P(X = c) = 0$ for every single point $c$. Three continuous distributions anchor nearly all engineering and CS coursework: **Uniform**, **Exponential**, and **Normal**.

## 5.1 Continuous Uniform Distribution: $U(a, b)$

- **Definition / Story:** Every subinterval of equal length inside $[a, b]$ ($a < b$) carries equal probability. It is the continuous analogue of "equally likely outcomes."
- **Conditions:** Bounded interval $[a, b]$ with no preferred sub-region (e.g., rounding error, phase angle, waiting for a strictly periodic bus arriving at random).
- **PDF and CDF:**
  $$f(x) = \begin{cases} \frac{1}{b - a} & \text{if } a \le x \le b, \\ 0 & \text{otherwise}, \end{cases} \qquad F(x) = \begin{cases} 0 & x < a, \\ \frac{x - a}{b - a} & a \le x \le b, \\ 1 & x > b. \end{cases}$$
  Notice $f(x)$ exceeds $1$ whenever $b - a < 1$ (valid because total area is $(b - a) \cdot \frac{1}{b - a} = 1$).
- **Mean & Variance (derivations):**
  - $E[X] = \int_{a}^{b} \frac{x}{b - a}\,dx = \frac{b^2 - a^2}{2(b - a)} = \frac{a + b}{2}$.
  - $E[X^2] = \int_{a}^{b} \frac{x^2}{b - a}\,dx = \frac{b^3 - a^3}{3(b - a)} = \frac{a^2 + ab + b^2}{3}$.
  - $\mathrm{Var}(X) = \frac{a^2 + ab + b^2}{3} - \frac{a^2 + 2ab + b^2}{4} = \frac{a^2 - 2ab + b^2}{12} = \frac{(b - a)^2}{12}$.
- **MGF:** $M_X(t) = \frac{e^{tb} - e^{ta}}{t(b - a)}$ for $t \ne 0$, and $M_X(0) = 1$ (by L'Hopital's rule).
- **Key Property (Universality Preview):** If $U \sim U(0, 1)$ and $F$ is a strictly increasing continuous CDF, then $X = F^{-1}(U)$ has CDF $F$ (the inverse-transform method behind random-number sampling!).

### Solved Example 1: Waiting for a Periodic Bus
A shuttle arrives strictly every 12 minutes. You walk up at a completely random time, so your wait $X \sim U(0, 12)$.
- $P(3 \le X \le 8) = \frac{8 - 3}{12} = \frac{5}{12} \approx 0.4167$.
- $P(X > 9) = \frac{12 - 9}{12} = \frac{1}{4} = 0.25$.
- $E[X] = \frac{0 + 12}{2} = 6$ minutes; $\mathrm{Var}(X) = \frac{12^2}{12} = 12$; $\mathrm{SD}(X) = \sqrt{12} \approx 3.4641$ minutes.

## 5.2 Exponential Distribution: $\mathrm{Exp}(\lambda)$

> **Parameterization Alert (Rate vs. Scale!):**
> - **Rate parameterization** (Study Hub, MIT 18.05, Blitzstein & Hwang, R `rexp`): $\lambda > 0$ = average events per unit time; $f(x) = \lambda e^{-\lambda x}$, mean $= 1/\lambda$.
> - **Scale parameterization** (Penn State STAT 414 `Def. 15.1`, `scipy.stats.expon(scale=theta)`): $\theta = 1/\lambda > 0$ = average waiting time; $f(x) = \frac{1}{\theta}e^{-x/\theta}$, mean $= \theta$.
> Always verify whether a given parameter is a **rate** or a **mean waiting time**! Below we use rate $\lambda$.

- **Definition / Story:** Waiting time $T$ until the first event in a Poisson process with constant rate $\lambda > 0$ (or time between consecutive Poisson events). Examples: time between support tickets, lifetime of a non-aging electronic component.
- **Conditions:** Continuous time $x \ge 0$, constant hazard/failure rate (no wear-out or aging!).
- **PDF, CDF, and Survival Function** (for $x \ge 0$; $0$ otherwise):
  $$f(x) = \lambda e^{-\lambda x}, \qquad F(x) = 1 - e^{-\lambda x}, \qquad P(X > x) = e^{-\lambda x}.$$
  *(Normalization check: $\int_0^\infty \lambda e^{-\lambda x}\,dx = \left[-e^{-\lambda x}\right]_0^\infty = 0 - (-1) = 1$.)*
- **Mean & Variance (derivation via integration by parts):**
  - Let $u = x, dv = \lambda e^{-\lambda x}\,dx \implies du = dx, v = -e^{-\lambda x}$:
    $$E[X] = \left[-x e^{-\lambda x}\right]_0^\infty + \int_0^\infty e^{-\lambda x}\,dx = 0 + \left[-\frac{e^{-\lambda x}}{\lambda}\right]_0^\infty = \frac{1}{\lambda}.$$
  - For $E[X^2]$, let $u = x^2, dv = \lambda e^{-\lambda x}\,dx \implies du = 2x\,dx, v = -e^{-\lambda x}$:
    $$E[X^2] = \left[-x^2 e^{-\lambda x}\right]_0^\infty + \frac{2}{\lambda}\int_0^\infty x(\lambda e^{-\lambda x})\,dx = 0 + \frac{2}{\lambda}E[X] = \frac{2}{\lambda^2}.$$
  - Variance: $\mathrm{Var}(X) = \frac{2}{\lambda^2} - \left(\frac{1}{\lambda}\right)^2 = \frac{1}{\lambda^2}$, so $\mathrm{SD}(X) = \frac{1}{\lambda}$ (note **mean = SD**!).
- **MGF:** $M_X(t) = \int_0^\infty \lambda e^{-(\lambda - t)x}\,dx = \frac{\lambda}{\lambda - t}$ for $t < \lambda$.

### Theorem 5.1: Memorylessness of the Exponential (Proof!)
For any real numbers $s, t \ge 0$:
$$P(X > s + t \mid X > s) = \frac{P(X > s + t)}{P(X > s)} = \frac{e^{-\lambda(s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = P(X > t). \quad \square$$
It is the **unique** continuous distribution on $[0, \infty)$ with this property (the continuous sibling of Geometric!).

### Connection to the Poisson Process (Derivation!)
Let $N(t) \sim \mathrm{Pois}(\lambda t)$ be the count of Poisson events in $[0, t]$, and let $T_1$ be the waiting time until the **first** event. The event $\{T_1 > t\}$ ("first event hasn't arrived yet by time $t$") is **identical** to $\{N(t) = 0\}$ ("zero events occurred in $[0, t]$"):
$$P(T_1 > t) = P(N(t) = 0) = \frac{e^{-\lambda t}(\lambda t)^0}{0!} = e^{-\lambda t} \implies F_{T_1}(t) = 1 - e^{-\lambda t}.$$
Differentiating yields $f_{T_1}(t) = F'_{T_1}(t) = \lambda e^{-\lambda t}$, proving $T_1 \sim \mathrm{Exp}(\lambda)$!

### Key Property: Minimum of Independent Exponentials
If $X_1 \sim \mathrm{Exp}(\lambda_1), \ldots, X_k \sim \mathrm{Exp}(\lambda_k)$ are independent, let $M = \min(X_1, \ldots, X_k)$ (time until the *first* component fails in a series system):
$$P(M > t) = P(X_1 > t, \ldots, X_k > t) = \prod_{i=1}^{k} e^{-\lambda_i t} = e^{-(\lambda_1 + \cdots + \lambda_k)t}.$$
Hence $\min(X_1, \ldots, X_k) \sim \mathrm{Exp}(\lambda_1 + \cdots + \lambda_k)$!

### Solved Example 2: Support Tickets and Component Failure
1. Support tickets arrive as a Poisson process at rate $\lambda = 3$ per hour (mean wait $1/3$ hour $= 20$ minutes). Let $T \sim \mathrm{Exp}(3)$ (in hours):
   - $P(T \le 0.5) = 1 - e^{-3(0.5)} = 1 - e^{-1.5} \approx 0.7769$ (77.7% chance within 30 minutes).
   - $P(T > 1) = e^{-3} \approx 0.0498$ (5.0%).
   - Given no ticket arrived in the first hour, $P(T > 1.5 \mid T > 1) = P(T > 0.5) = e^{-1.5} \approx 0.2231$.
2. A series system uses two independent components with failure rates $\lambda_1 = 0.02$/day and $\lambda_2 = 0.03$/day. The time to first failure is $M \sim \mathrm{Exp}(0.05)$:
   - Mean lifetime: $1/0.05 = 20$ days.
   - Probability the system fails within 10 days: $P(M \le 10) = 1 - e^{-0.05(10)} = 1 - e^{-0.5} \approx 0.3935$.

### Solved Example 3: Cross-Checking Exponential vs. Poisson
Customers enter a shop at rate $6$ per hour. Find the probability of **no customer in the first 10 minutes** ($t = 10/60 = 1/6$ hour):
- **Via Poisson:** $N(1/6) \sim \mathrm{Pois}(6 \times 1/6) = \mathrm{Pois}(1)$, so $P(N = 0) = e^{-1} \approx 0.3679$.
- **Via Exponential:** $T_1 \sim \mathrm{Exp}(6)$, so $P(T_1 > 1/6) = e^{-6(1/6)} = e^{-1} \approx 0.3679$. Exact match!

## 5.3 Normal (Gaussian) Distribution: $N(\mu, \sigma^2)$

- **Definition / Story:** The classic symmetric "bell curve" parameterized by mean $\mu \in \mathbb{R}$ and variance $\sigma^2 > 0$ ($\sigma = \mathrm{SD} > 0$). Ubiquitous because sums/averages of many small independent effects converge to Normal (Central Limit Theorem, Chapter 6).
- **PDF:**
  $$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x - \mu)^2}{2\sigma^2}\right), \qquad -\infty < x < \infty.$$
- **Key Shape Properties:** Symmetric around $\mu$ (mean = median = mode = $\mu$), strictly positive everywhere, unimodal, with inflection points at $x = \mu \pm \sigma$.
- **Gaussian Integral (normalization note):** Setting $z = (x - \mu)/\sigma$ reduces the integral to $I = \int_{-\infty}^{\infty} e^{-z^2/2}\,dz$. Squaring and switching to polar coordinates ($x = r\cos\theta, y = r\sin\theta$):
  $$I^2 = \int_0^{2\pi}\int_0^\infty r e^{-r^2/2}\,dr\,d\theta = 2\pi \left[-e^{-r^2/2}\right]_0^\infty = 2\pi \implies I = \sqrt{2\pi}.$$
- **No closed-form CDF:** Probabilities are evaluated numerically via the **Standard Normal** $Z \sim N(0, 1)$, whose CDF is written $\Phi(z) = P(Z \le z) = \int_{-\infty}^{z} \frac{1}{\sqrt{2\pi}} e^{-t^2/2}\,dt$.

### Standardization (Z-score)
If $X \sim N(\mu, \sigma^2)$, then:
$$Z = \frac{X - \mu}{\sigma} \sim N(0, 1), \qquad P(a \le X \le b) = \Phi\left(\frac{b - \mu}{\sigma}\right) - \Phi\left(\frac{a - \mu}{\sigma}\right).$$
Symmetry gives $\Phi(-z) = 1 - \Phi(z)$ and $P(-z \le Z \le z) = 2\Phi(z) - 1$.

### The Empirical Rule (68-95-99.7 Rule)
For **any** Normal random variable $X \sim N(\mu, \sigma^2)$:
- $P(\mu - 1\sigma \le X \le \mu + 1\sigma) = \Phi(1) - \Phi(-1) \approx 0.6827$ (**68%**).
- $P(\mu - 2\sigma \le X \le \mu + 2\sigma) = \Phi(2) - \Phi(-2) \approx 0.9545$ (**95%**).
- $P(\mu - 3\sigma \le X \le \mu + 3\sigma) = \Phi(3) - \Phi(-3) \approx 0.9973$ (**99.7%**).

Common one-sided upper-tail critical values $z_\alpha$ (satisfying $P(Z > z_\alpha) = \alpha$, i.e., $\Phi(z_\alpha) = 1 - \alpha$):
- $z_{0.05} \approx 1.6449$ (often $1.645$) $\implies$ central 90% is $\mu \pm 1.645\sigma$.
- $z_{0.025} \approx 1.9600$ (often $1.96$) $\implies$ central 95% is $\mu \pm 1.96\sigma$.
- $z_{0.005} \approx 2.5758$ (often $2.576$) $\implies$ central 99% is $\mu \pm 2.576\sigma$.

### MGF, Linear Scaling, and Sums of Independent Normals
- **MGF:** Completing the square in the integral yields $M_X(t) = \exp\left(\mu t + \frac{1}{2}\sigma^2 t^2\right)$ for all $t \in \mathbb{R}$.
- **Affine transformation:** If $X \sim N(\mu, \sigma^2)$ and $a \ne 0$, then $aX + b \sim N(a\mu + b, a^2\sigma^2)$.
- **Closure under addition:** If $X \sim N(\mu_1, \sigma_1^2)$ and $Y \sim N(\mu_2, \sigma_2^2)$ are **independent**, then:
  $$M_{X+Y}(t) = M_X(t)M_Y(t) = \exp\left((\mu_1 + \mu_2)t + \frac{1}{2}(\sigma_1^2 + \sigma_2^2)t^2\right),$$
  so by MGF uniqueness, $X + Y \sim N(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$! *(Remember variances add, never standard deviations!)*

### Solved Example 4: Exam Scores
Scores on a standardized exam follow $X \sim N(72, 8^2)$ ($\mu = 72, \sigma = 8$).
1. **Probability of scoring above 85:** $z = \frac{85 - 72}{8} = 1.625$. Thus $P(X > 85) = 1 - \Phi(1.625) \approx 0.0521$ (5.2%).
2. **Probability between 60 and 80:** $z_1 = \frac{60 - 72}{8} = -1.5$, $z_2 = \frac{80 - 72}{8} = 1.0$.
   $$P(60 \le X \le 80) = \Phi(1.0) - \Phi(-1.5) \approx 0.8413 - 0.0668 = 0.7745 \quad (77.5\%).$$
3. **Cutoff for the top 10% (90th percentile):** Find $z_{0.10}$ with $\Phi(z) = 0.90 \implies z \approx 1.2816$.
   $$x = \mu + z\sigma = 72 + 1.2816(8) \approx 82.25.$$

## 5.4 Normal Approximation to Discrete Distributions & Continuity Correction

By the Central Limit Theorem (Chapter 6), discrete counts made of many independent pieces look bell-shaped when their mean and variance are large:
- **Binomial:** $X \sim \mathrm{Bin}(n, p) \approx N(np, np(1 - p))$.
  - *Rule of thumb:* Penn State STAT 414 (`Lesson28.html`) uses $np \ge 5$ **and** $n(1 - p) \ge 5$. Many stricter textbooks require $np \ge 10$ and $n(1 - p) \ge 10$.
- **Poisson:** $X \sim \mathrm{Pois}(\lambda) \approx N(\lambda, \lambda)$ (common rule of thumb: $\lambda \ge 10$ or $\ge 20$).

### Why the $\pm 0.5$ Continuity Correction Matters
A discrete histogram places a unit-width bar centered at each integer $k$, spanning $[k - 0.5, k + 0.5]$. Treating a discrete probability $P(X = k)$ as a single point on a Normal curve would give $0$! Including the full bar width gives:

| Discrete Probability (integer $a, b, k$) | Continuity-Corrected Normal Approximation |
| :--- | :--- |
| $P(X = k)$ | $P(k - 0.5 \le Y \le k + 0.5)$ |
| $P(X \le k)$ | $P(Y \le k + 0.5)$ |
| $P(X < k)$ (i.e., $X \le k - 1$) | $P(Y \le k - 0.5)$ |
| $P(X \ge k)$ | $P(Y \ge k - 0.5)$ |
| $P(X > k)$ (i.e., $X \ge k + 1$) | $P(Y \ge k + 0.5)$ |
| $P(a \le X \le b)$ | $P(a - 0.5 \le Y \le b + 0.5)$ |

### Solved Example 5: Fair Coin Tosses (With vs. Without Continuity Correction)
Toss a fair coin $n = 100$ times: $X \sim \mathrm{Bin}(100, 0.5)$, so $\mu = 50$, $\sigma = \sqrt{100(0.5)(0.5)} = 5$. (Here $np = n(1-p) = 50 \gg 10$.)
1. **$P(45 \le X \le 55)$:**
   - **Exact Binomial:** $0.728747$.
   - **Normal WITH continuity correction:** $P(44.5 \le Y \le 55.5) = \Phi(1.1) - \Phi(-1.1) = 0.728668$ (error: $0.00008$!).
   - **Normal WITHOUT continuity correction:** $P(45 \le Y \le 55) = \Phi(1.0) - \Phi(-1.0) = 0.682689$ (off by 4.6 percentage points!).
2. **$P(X = 50)$:**
   - **Exact Binomial:** $0.079589$.
   - **Normal WITH continuity correction:** $P(49.5 \le Y \le 50.5) = \Phi(0.1) - \Phi(-0.1) = 0.079656$ (error: $0.00007$!).

### Solved Example 6: Normal Approximation to Poisson
A call center receives calls at mean rate $\lambda = 25$/hour. Find $P(X \ge 30)$ using $Y \sim N(25, 25)$ ($\mu = 25, \sigma = 5$):
- **Exact Poisson($25$):** $0.182104$.
- **Normal WITH continuity correction:** $P(Y \ge 29.5) = 1 - \Phi\left(\frac{29.5 - 25}{5}\right) = 1 - \Phi(0.9) = 0.184060$ (error: $0.0020$).
- **Normal WITHOUT continuity correction:** $P(Y \ge 30) = 1 - \Phi(1.0) = 0.158655$ (error: $0.0234$).

## 5.5 Extensions (Flagged: Beyond First-Pass Core)

These continuous families appear in later Probability & Mathematical Statistics units (STAT 414 Lessons 15, 23, 26; MIT 18.05 Classes 15, 18, 19) and are summarized here for reference:

| Distribution | Key Relationship / Definition | Mean | Variance | Typical Use |
| :--- | :--- | :--- | :--- | :--- |
| **Gamma($\alpha, \lambda$)** (rate) | Sum of $\alpha$ i.i.d. $\mathrm{Exp}(\lambda)$ when $\alpha \in \mathbb{Z}^+$ (Erlang). Uses $\Gamma(\alpha) = \int_0^\infty u^{\alpha-1} e^{-u}\,du$. | $\alpha/\lambda$ | $\alpha/\lambda^2$ | Wait time for $\alpha$-th Poisson event |
| **Chi-Square ($\chi^2_\nu$)** | $Z_1^2 + \cdots + Z_\nu^2$ for i.i.d. $N(0,1)$; equals $\mathrm{Gamma}(\nu/2, 1/2)$ | $\nu$ | $2\nu$ | Sample variance $S^2$, goodness-of-fit tests |
| **Student's $t(\nu)$** | $Z / \sqrt{\chi^2_\nu / \nu}$ (independent $Z, \chi^2_\nu$); symmetric, heavier tails than $N(0,1)$, converges to $N(0,1)$ as $\nu \to \infty$ | $0$ ($\nu > 1$) | $\frac{\nu}{\nu-2}$ ($\nu > 2$) | Confidence intervals & tests when $\sigma$ is unknown |
| **Beta / $F$** | Beta lives on $[0, 1]$ (conjugate prior for Bernoulli/Binomial); $F_{\nu_1, \nu_2}$ is ratio of scaled $\chi^2$ RVs | varies | varies | Bayesian inference, ANOVA / variance ratios |

## 5.6 Master Comparison Table (Core Continuous Distributions)

| Distribution | Support | PDF $f(x)$ | CDF $F(x)$ | $E[X]$ | $\mathrm{Var}(X)$ | Defining Property |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $U(a, b)$ | $[a, b]$ | $\frac{1}{b-a}$ | $\frac{x-a}{b-a}$ | $\frac{a+b}{2}$ | $\frac{(b-a)^2}{12}$ | Equal density everywhere |
| $\mathrm{Exp}(\lambda)$ (rate) | $[0, \infty)$ | $\lambda e^{-\lambda x}$ | $1 - e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ | Memoryless; Poisson wait |
| $N(\mu, \sigma^2)$ | $(-\infty, \infty)$ | $\frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\Phi\!\left(\frac{x-\mu}{\sigma}\right)$ | $\mu$ | $\sigma^2$ | Symmetric bell; CLT limit |

## 5.7 Common Mistakes & Pitfalls

1. **Confusing variance $\sigma^2$ with standard deviation $\sigma$ in $N(\mu, \sigma^2)$:** In $N(72, 64)$, $\sigma = 8$, not $64$!
2. **Mixing rate $\lambda$ and scale $\theta = 1/\lambda$ for Exponential:** If average lifetime is 10 hours, $\lambda = 0.1$/hour (NOT $\lambda = 10$!).
3. **Forgetting to add variances (not SDs)** for independent sums: $\mathrm{SD}(X + Y) = \sqrt{\sigma_X^2 + \sigma_Y^2} \ne \sigma_X + \sigma_Y$.
4. **Skipping continuity correction** on moderate-$n$ Normal approximations (can introduce several percentage points of error).
5. **Assuming the Exponential distribution applies to aging systems** (e.g., mechanical wear-out violates memorylessness).

## 5.8 Quick Self-Check Questions

1. If $X \sim U(2, 10)$, find $P(X \le 5)$ and $\mathrm{Var}(X)$.
   - *Answer:* $P(X \le 5) = 3/8 = 0.375$; $\mathrm{Var}(X) = (10-2)^2/12 = 64/12 = 16/3 \approx 5.3333$.
2. A server crashes on average once every 50 hours (memoryless). What is $\lambda$, and what is $P(\text{survives} > 50\text{ hours})$?
   - *Answer:* $\lambda = 1/50 = 0.02$/hr; $P(T > 50) = e^{-1} \approx 0.3679$. (Notice the median wait is $\frac{\ln 2}{\lambda} \approx 34.66$ hours, shorter than the mean because of right skew!)
3. If $X \sim N(10, 4)$ and $Y \sim N(5, 5)$ are independent, what is the distribution of $X - Y$?
   - *Answer:* $X - Y = X + (-1)Y \sim N(10 - 5, 4 + (-1)^2 \cdot 5) = N(5, 9)$ (mean 5, **variance 9**, SD 3; variances still *add* when subtracting independent RVs!).
