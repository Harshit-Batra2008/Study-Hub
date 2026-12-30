# Chapter 6: Joint Distributions, Limit Theorems, and Statistical Inference

> **Prerequisites:** Chapters 1 to 5, multivariable calculus basics (double integrals, partial derivatives) for continuous joint PDFs.
> **Primary Alignment:** Penn State STAT 414 (Lessons 17, 18, 19, 20, 22, 24, 26, 27); MIT 18.05 (Classes 6b, 7, 10, 17-18, 22-23); Blitzstein & Hwang (Chapters 7, 8, 9, 10).

## 6.1 Joint, Marginal, and Conditional Distributions

When two random variables $X$ and $Y$ live on the same probability space, their simultaneous behavior is governed by their **joint distribution**:

| Concept | Discrete ($X, Y$) | Continuous ($X, Y$) |
| :--- | :--- | :--- |
| **Joint function** | $p(x, y) = P(X = x, Y = y) \ge 0$ | $f(x, y) \ge 0$ |
| **Normalization** | $\sum_x \sum_y p(x, y) = 1$ | $\int_{-\infty}^{\infty}\int_{-\infty}^{\infty} f(x, y)\,dx\,dy = 1$ |
| **Region probability** | $P((X, Y) \in R) = \sum_{(x,y)\in R} p(x, y)$ | $P((X, Y) \in R) = \iint_R f(x, y)\,dx\,dy$ |
| **Marginal of $X$** | $p_X(x) = \sum_y p(x, y)$ | $f_X(x) = \int_{-\infty}^{\infty} f(x, y)\,dy$ |
| **Marginal of $Y$** | $p_Y(y) = \sum_x p(x, y)$ | $f_Y(y) = \int_{-\infty}^{\infty} f(x, y)\,dx$ |
| **Conditional of $X \mid Y = y$** | $p_{X \mid Y}(x \mid y) = \frac{p(x, y)}{p_Y(y)}$ ($p_Y(y) > 0$) | $f_{X \mid Y}(x \mid y) = \frac{f(x, y)}{f_Y(y)}$ ($f_Y(y) > 0$) |

*(Intuition: "Marginalizing" sums or integrates out the unwanted variable. Notice that for continuous RVs, $P(Y = y) = 0$, yet the conditional density $f_{X \mid Y}(x \mid y) = f(x, y)/f_Y(y)$ is still a valid density in $x$ because $\int f(x, y)\,dx = f_Y(y)$.)*

- **2D LOTUS:** $E[g(X, Y)] = \sum_x \sum_y g(x, y) p(x, y)$ (discrete) or $\iint g(x, y) f(x, y)\,dx\,dy$ (continuous).
- **Conditional expectation:** $E[X \mid Y = y] = \sum_x x\,p_{X \mid Y}(x \mid y)$ (or $\int x\,f_{X \mid Y}(x \mid y)\,dx$).
- **Law of Total Expectation (Tower Property):** $E[X] = E[E[X \mid Y]]$ (averaging conditional means over $Y$ recovers the unconditional mean $E[X]$).

### Independence of Random Variables
$X$ and $Y$ are **independent** if and only if for all $x, y$:
$$p(x, y) = p_X(x)\,p_Y(y) \quad \text{(discrete)}, \qquad f(x, y) = f_X(x)\,f_Y(y) \quad \text{(continuous)}.$$
*(Equivalently, $P(X \le x, Y \le y) = F_X(x) F_Y(y)$ for all $x, y$.)*

**Support Check (Classic Exam Trap!):** A necessary condition for independence is that the joint support is a **Cartesian product** (a rectangle, possibly infinite). If the support has a diagonal constraint such as $0 \le x \le y \le 1$ (triangular support), $X$ and $Y$ are **automatically dependent**, even if $f(x, y)$ looks like a product of an $x$-function and a $y$-function! (Conversely, rectangular support does *not* guarantee independence; you still must check factorization.)

If $X$ and $Y$ are independent, then $E[g(X) h(Y)] = E[g(X)]\,E[h(Y)]$ (in particular, $E[XY] = E[X]E[Y]$).

## 6.2 Covariance, Correlation, and $\mathrm{Var}(X + Y)$

**Covariance** measures the *linear* co-movement of two random variables with finite means $\mu_X, \mu_Y$:
$$\mathrm{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)].$$
**Shortcut derivation:** Expanding and using linearity of expectation:
$$\mathrm{Cov}(X, Y) = E[XY - \mu_Y X - \mu_X Y + \mu_X \mu_Y] = E[XY] - \mu_Y \mu_X - \mu_X \mu_Y + \mu_X \mu_Y = E[XY] - E[X]E[Y].$$

### Properties of Covariance
1. $\mathrm{Cov}(X, X) = \mathrm{Var}(X)$, and $\mathrm{Cov}(X, Y) = \mathrm{Cov}(Y, X)$ (symmetry).
2. $\mathrm{Cov}(aX + b, cY + d) = ac\,\mathrm{Cov}(X, Y)$ (shift invariance, multiplicative scaling).
3. Bilinearity: $\mathrm{Cov}(X + Z, Y) = \mathrm{Cov}(X, Y) + \mathrm{Cov}(Z, Y)$.
4. **Independence $\implies \mathrm{Cov}(X, Y) = 0$:** Because independent RVs satisfy $E[XY] = E[X]E[Y]$, we immediately get $\mathrm{Cov}(X, Y) = E[X]E[Y] - E[X]E[Y] = 0$.

### Theorem 6.1: Variance of a Sum (Proof!)
$$\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y).$$
*Proof:* Let $\mu_X = E[X], \mu_Y = E[Y]$, so $E[X + Y] = \mu_X + \mu_Y$.
$$\mathrm{Var}(X + Y) = E\big[((X - \mu_X) + (Y - \mu_Y))^2\big] = E[(X - \mu_X)^2] + E[(Y - \mu_Y)^2] + 2E[(X - \mu_X)(Y - \mu_Y)]$$
$$= \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\,\mathrm{Cov}(X, Y). \quad \square$$
More generally, $\mathrm{Var}(aX + bY) = a^2\mathrm{Var}(X) + b^2\mathrm{Var}(Y) + 2ab\,\mathrm{Cov}(X, Y)$. Only when $X, Y$ are uncorrelated ($\mathrm{Cov}(X, Y) = 0$, e.g., independent) does this simplify to $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$.

### Pearson Correlation Coefficient ($\rho_{XY}$)
Because covariance carries units of $(X\text{-units}) \times (Y\text{-units})$, we standardize it (assuming $\sigma_X > 0, \sigma_Y > 0$):
$$\rho_{XY} = \mathrm{Corr}(X, Y) = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y}.$$

### Theorem 6.2: Correlation Bounds $-1 \le \rho_{XY} \le 1$ (Proof!)
Let $Z_X = \frac{X - \mu_X}{\sigma_X}$ and $Z_Y = \frac{Y - \mu_Y}{\sigma_Y}$. Both have mean $0$ and variance $1$, and $\mathrm{Cov}(Z_X, Z_Y) = \rho_{XY}$. Because variance is always non-negative:
$$0 \le \mathrm{Var}(Z_X + Z_Y) = 1 + 1 + 2\rho_{XY} \implies \rho_{XY} \ge -1,$$
$$0 \le \mathrm{Var}(Z_X - Z_Y) = 1 + 1 - 2\rho_{XY} \implies \rho_{XY} \le +1.$$
Combining gives $-1 \le \rho_{XY} \le 1$! Equality $\rho_{XY} = \pm 1$ holds iff $Y = aX + b$ with $a > 0$ (for $+1$) or $a < 0$ (for $-1$) with probability $1$. $\square$

### Crucial Counterexample: Zero Covariance $\not\Rightarrow$ Independence!
Let $X$ take values $\{-1, 0, 1\}$ with equal probability $1/3$ each, and set **$Y = X^2$**.
- $Y$ is **100% determined** by $X$ (strongly dependent!).
- Yet $E[X] = \frac{-1 + 0 + 1}{3} = 0$, and $X Y = X^3$ takes values $\{-1, 0, 1\}$ equally, so $E[XY] = 0$.
- Therefore $\mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y] = 0 - 0 = 0$, so $\rho_{XY} = 0$!

**Takeaway:** $\rho_{XY} = 0$ only rules out a *linear* relationship; nonlinear dependence can still be total. Also remember **correlation $\ne$ causation** (confounders or reverse causality can produce high $|\rho|$).

### Solved Example 1: Joint Discrete PMF Table
Let $(X, Y)$ have support $\{0, 1\} \times \{1, 2, 3\}$ with joint PMF:

| $X \setminus Y$ | $y = 1$ | $y = 2$ | $y = 3$ | Marginal $p_X(x)$ |
| :---: | :---: | :---: | :---: | :---: |
| $x = 0$ | $0.1$ | $0.2$ | $0.1$ | **$0.4$ ($2/5$)** |
| $x = 1$ | $0.1$ | $0.2$ | $0.3$ | **$0.6$ ($3/5$)** |
| **Marginal $p_Y(y)$** | **$0.2$ ($1/5$)** | **$0.4$ ($2/5$)** | **$0.4$ ($2/5$)** | **$1.0$** |

1. **Conditional:** $P(Y = 2 \mid X = 1) = \frac{0.2}{0.6} = \frac{1}{3}$.
2. **Independence check:** $p(1, 3) = 0.3 \ne p_X(1)p_Y(3) = (0.6)(0.4) = 0.24 \implies$ **dependent**.
3. **Means & Variances:**
   - $E[X] = 0(0.4) + 1(0.6) = 3/5 = 0.6$; $\mathrm{Var}(X) = (0.6)(0.4) = 6/25 = 0.24$.
   - $E[Y] = 1(0.2) + 2(0.4) + 3(0.4) = 11/5 = 2.2$; $E[Y^2] = 1(0.2) + 4(0.4) + 9(0.4) = 5.4$; $\mathrm{Var}(Y) = 5.4 - 2.2^2 = 0.56 = 14/25$.
4. **Covariance & Correlation:**
   - $E[XY] = 1(0.1) + 2(0.2) + 3(0.3) = 1.4 = 7/5$ (only $x = 1$ terms survive).
   - $\mathrm{Cov}(X, Y) = 7/5 - (3/5)(11/5) = 35/25 - 33/25 = 2/25 = 0.08$.
   - $\rho_{XY} = \frac{0.08}{\sqrt{0.24 \times 0.56}} = \frac{2}{\sqrt{84}} \approx 0.2182$.
5. **Sum variance:** $\mathrm{Var}(X + Y) = \frac{6}{25} + \frac{14}{25} + 2\left(\frac{2}{25}\right) = \frac{24}{25} = 0.96$.

### Solved Example 2: Continuous Joint PDF on a Triangle
Let $f(x, y) = 8xy$ on the triangle $0 \le x \le y \le 1$, and $0$ otherwise.
1. **Verify normalization:** $\int_0^1 \int_0^y 8xy\,dx\,dy = \int_0^1 4y^3\,dy = [y^4]_0^1 = 1$.
2. **Marginals:**
   - $f_X(x) = \int_x^1 8xy\,dy = 4x[y^2]_x^1 = 4x(1 - x^2)$ for $0 \le x \le 1$.
   - $f_Y(y) = \int_0^y 8xy\,dx = 4y^3$ for $0 \le y \le 1$.
3. **Not independent:** Triangular support (and $f_X(x)f_Y(y) = 16xy^3(1-x^2) \ne 8xy$).
4. **Conditional PDF:** $f_{X \mid Y}(x \mid y) = \frac{8xy}{4y^3} = \frac{2x}{y^2}$ for $0 \le x \le y$ (valid density in $x$: $\int_0^y \frac{2x}{y^2}\,dx = 1$).
5. **Moments & Correlation:**
   - $E[X] = \int_0^1 4x^2(1-x^2)\,dx = 4(\frac{1}{3} - \frac{1}{5}) = \frac{8}{15}$; $E[X^2] = 4(\frac{1}{4} - \frac{1}{6}) = \frac{1}{3}$; $\mathrm{Var}(X) = \frac{1}{3} - \frac{64}{225} = \frac{11}{225}$.
   - $E[Y] = \int_0^1 4y^4\,dy = \frac{4}{5}$; $E[Y^2] = \frac{2}{3}$; $\mathrm{Var}(Y) = \frac{2}{3} - \frac{16}{25} = \frac{2}{75}$.
   - $E[XY] = \int_0^1 y \int_0^y 8x^2 y\,dx\,dy = \int_0^1 \frac{8}{3}y^5\,dy = \frac{4}{9}$.
   - $\mathrm{Cov}(X, Y) = \frac{4}{9} - \frac{8}{15}\cdot\frac{4}{5} = \frac{100 - 96}{225} = \frac{4}{225}$; $\rho_{XY} = \frac{4/225}{\sqrt{(11/225)(6/225)}} = \frac{4}{\sqrt{66}} \approx 0.4924$.

## 6.3 Transformations of a Single Random Variable: $Y = g(X)$

- **Linear:** If $Y = aX + b$ ($a \ne 0$) and $X$ is continuous, $f_Y(y) = \frac{1}{|a|} f_X\!\left(\frac{y - b}{a}\right)$.
- **General CDF Method (always works, even when $g$ is many-to-one!):**
  1. Find the support of $Y$.
  2. Express $F_Y(y) = P(g(X) \le y)$ as an event in terms of $X$ and evaluate via $F_X$.
  3. Differentiate: $f_Y(y) = F_Y'(y)$ on the support of $Y$.
- **1D Change-of-Variable (Jacobian) Shortcut:** If $g$ is strictly monotonic and differentiable on the support of $X$:
  $$f_Y(y) = f_X(g^{-1}(y))\left|\frac{d}{dy} g^{-1}(y)\right|.$$
  *(Multivariate 2D Jacobians are flagged as an extension in STAT 414 Lesson 23.)*

### Solved Example 3: Squaring a Uniform RV ($Y = X^2$)
Let $X \sim U(-1, 1)$, so $f_X(x) = 1/2$ on $[-1, 1]$ and $F_X(x) = (x+1)/2$. Find the PDF of $Y = X^2$.
1. Support of $Y$: $[0, 1]$. (Note $g(x) = x^2$ is *two-to-one*!)
2. For $0 < y < 1$:
   $$F_Y(y) = P(X^2 \le y) = P(-\sqrt{y} \le X \le \sqrt{y}) = F_X(\sqrt{y}) - F_X(-\sqrt{y}) = \frac{\sqrt{y} + 1}{2} - \frac{-\sqrt{y} + 1}{2} = \sqrt{y}.$$
3. Differentiate: $f_Y(y) = \frac{1}{2\sqrt{y}}$ for $0 < y < 1$ (and $0$ otherwise).
4. Sanity checks: $\int_0^1 \frac{1}{2\sqrt{y}}\,dy = [\sqrt{y}]_0^1 = 1$; $E[Y] = \int_0^1 \frac{1}{2}\sqrt{y}\,dy = \frac{1}{3}$, matching $E[X^2] = \mathrm{Var}(X) = \frac{2^2}{12} = \frac{1}{3}$!

*(By the exact same CDF method, if $Z \sim N(0, 1)$, then $Y = Z^2$ yields $f_Y(y) = \frac{1}{\sqrt{2\pi y}}e^{-y/2}$ for $y > 0$, which is $\chi^2_1$!)*

## 6.4 Sampling Distributions and Bessel's Correction

Let $X_1, X_2, \ldots, X_n$ be an **i.i.d. random sample** from a population with mean $\mu$ and variance $\sigma^2$.

- **Sample mean:** $\bar{X}_n = \frac{1}{n}\sum_{i=1}^{n} X_i$.
  - $E[\bar{X}_n] = \frac{1}{n}\sum_{i=1}^{n} \mu = \mu$ (**unbiased** for $\mu$!).
  - By independence, $\mathrm{Var}(\bar{X}_n) = \frac{1}{n^2}\sum_{i=1}^{n} \sigma^2 = \frac{\sigma^2}{n}$, so the **standard error** is $\mathrm{SE}(\bar{X}_n) = \frac{\sigma}{\sqrt{n}}$.
- **Sample variance (unbiased):** $S^2 = \frac{1}{n - 1}\sum_{i=1}^{n} (X_i - \bar{X}_n)^2$.

**Why divide by $n - 1$? (Proof that $E[S^2] = \sigma^2$, Bessel's Correction):**
Add and subtract $\mu$ inside the sum:
$$\sum_{i=1}^{n}(X_i - \mu)^2 = \sum_{i=1}^{n}\big((X_i - \bar{X}) + (\bar{X} - \mu)\big)^2 = \sum_{i=1}^{n}(X_i - \bar{X})^2 + n(\bar{X} - \mu)^2,$$
since the cross-term $2(\bar{X}-\mu)\sum_{i=1}^n (X_i - \bar{X}) = 0$. Taking expectations gives:
$$n\sigma^2 = E\!\left[\sum_{i=1}^{n}(X_i - \bar{X})^2\right] + n\,\mathrm{Var}(\bar{X}) = E\!\left[\sum_{i=1}^{n}(X_i - \bar{X})^2\right] + \sigma^2.$$
Thus $E\!\left[\sum_{i=1}^n (X_i - \bar{X})^2\right] = (n - 1)\sigma^2$. Dividing by $n - 1$ yields **$E[S^2] = \sigma^2$**! $\square$

## 6.5 Weak Law of Large Numbers (WLLN) and Central Limit Theorem (CLT)

### Theorem 6.3: Weak Law of Large Numbers (WLLN)
Let $X_1, X_2, \ldots$ be i.i.d. with finite mean $\mu$ and finite variance $\sigma^2$. For every $\varepsilon > 0$:
$$\lim_{n \to \infty} P(|\bar{X}_n - \mu| \ge \varepsilon) = 0.$$
*Proof:* Apply Chebyshev's inequality (Chapter 3) to $\bar{X}_n$, which has mean $\mu$ and variance $\sigma^2/n$:
$$0 \le P(|\bar{X}_n - \mu| \ge \varepsilon) \le \frac{\mathrm{Var}(\bar{X}_n)}{\varepsilon^2} = \frac{\sigma^2}{n\varepsilon^2} \;\longrightarrow\; 0 \quad \text{as } n \to \infty. \quad \square$$
*(Note: The Strong Law of Large Numbers states $P(\lim_{n \to \infty}\bar{X}_n = \mu) = 1$, a stronger result requiring measure theory. WLLN guarantees convergence in probability.)*

### Theorem 6.4: Central Limit Theorem (CLT)
Let $X_1, X_2, \ldots$ be i.i.d. from **any** distribution with finite mean $\mu$ and finite positive variance $0 < \sigma^2 < \infty$. Let $S_n = \sum_{i=1}^n X_i$ and $\bar{X}_n = S_n/n$. Then as $n \to \infty$:
$$Z_n = \frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}} = \frac{S_n - n\mu}{\sigma\sqrt{n}} \;\to\; N(0, 1) \quad (\text{in distribution}),$$
meaning $P(Z_n \le z) \to \Phi(z)$ for every $z \in \mathbb{R}$.

- **Practical guideline:** Exact normality holds for all $n \ge 1$ when $X_i$ are already Normal. For skewed distributions, PSU STAT 414 (`Lesson27.html`) notes $n \ge 25$ or $30$ typically yields a good approximation; heavily skewed or heavy-tailed data may require larger $n$. (If $\sigma^2 = \infty$ or $\mu$ does not exist, e.g., Cauchy, CLT does **not** apply!)
- *(Note on proof: Standard proofs show the MGF or characteristic function of $Z_n$ converges to $e^{t^2/2}$; deferred as an advanced topic.)*

### Solved Example 4: CLT for Package Weights
Individual shipping packages have unknown (non-Normal) weight distribution with $\mu = 500\text{ g}$ and $\sigma = 20\text{ g}$. A pallet contains $n = 64$ independent packages.
- Standard error of sample mean: $\mathrm{SE} = \frac{20}{\sqrt{64}} = \frac{20}{8} = 2.5\text{ g}$. By CLT, $\bar{X}_{64} \approx N(500, 2.5^2)$.
1. **$P(\bar{X}_{64} > 504)$:** $z = \frac{504 - 500}{2.5} = 1.60 \implies P \approx 1 - \Phi(1.60) \approx 0.0548$ (5.5%).
2. **$P(496 \le \bar{X}_{64} \le 505)$:** $z_1 = -1.60, z_2 = 2.00 \implies \Phi(2.00) - \Phi(-1.60) \approx 0.9225$ (92.2%).
3. **Total pallet weight $S_{64}$:** $E[S_{64}] = 64(500) = 32{,}000\text{ g}$, $\mathrm{SD}(S_{64}) = 20\sqrt{64} = 160\text{ g}$.
   $$P(S_{64} > 32{,}200) = P\!\left(Z > \frac{32{,}200 - 32{,}000}{160}\right) = 1 - \Phi(1.25) \approx 0.10565 \quad (10.6\%).$$

## 6.6 Point Estimation and Maximum Likelihood (MLE)

In **statistics**, we reverse the direction of probability: instead of knowing parameters and predicting data, we observe data $x_1, \ldots, x_n$ and estimate an unknown parameter $\theta$.

- **Estimator $\hat{\theta}(X_1, \ldots, X_n)$:** Random variable (function of the sample). Its realized number on observed data is an **estimate**.
- **Bias:** $\mathrm{Bias}(\hat{\theta}) = E[\hat{\theta}] - \theta$. An estimator is **unbiased** if $E[\hat{\theta}] = \theta$ (e.g., $\bar{X}$ for $\mu$, $S^2$ with $n-1$ for $\sigma^2$).
- **Mean Squared Error:** $\mathrm{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2] = \mathrm{Var}(\hat{\theta}) + (\mathrm{Bias}(\hat{\theta}))^2$.
- **Consistency:** $\hat{\theta}_n \to \theta$ in probability as $n \to \infty$ (WLLN shows $\bar{X}_n$ is consistent for $\mu$).

### Probability vs. Likelihood (MIT 18.05 Core Distinction)
- **Probability** $p(x_1, \ldots, x_n \mid \theta)$: $\theta$ is fixed, data varies (sums/integrates to $1$ over data).
- **Likelihood** $L(\theta; x_1, \ldots, x_n) = p(x_1, \ldots, x_n \mid \theta)$: observed data is fixed, $\theta$ varies (need **not** sum or integrate to $1$ over $\theta$!).

The **Maximum Likelihood Estimator (MLE)** picks the parameter value $\hat{\theta}_{\text{MLE}}$ that maximizes $L(\theta)$, or equivalently maximizes the **log-likelihood** $\ell(\theta) = \ln L(\theta)$ (since $\ln$ is strictly increasing and turns products into sums).

### Solved Example 5: MLE for a Bernoulli / Binomial Parameter
Out of $n = 25$ independent users, $k = 18$ convert. Estimate the conversion probability $p \in (0, 1)$.
1. Likelihood: $L(p) = \binom{25}{18} p^{18}(1 - p)^7$.
2. Log-likelihood (dropping the constant $\ln\binom{25}{18}$): $\ell(p) = 18\ln p + 7\ln(1 - p) + C$.
3. Differentiate and set to $0$:
   $$\ell'(p) = \frac{18}{p} - \frac{7}{1 - p} = 0 \implies 18(1 - p) = 7p \implies 25p = 18 \implies \hat{p}_{\text{MLE}} = \frac{18}{25} = 0.72.$$
4. Check second derivative: $\ell''(p) = -\frac{18}{p^2} - \frac{7}{(1-p)^2} < 0$ everywhere on $(0, 1)$, confirming a unique global maximum!

*(Quick bonus: For i.i.d. $X_1, \ldots, X_n \sim \mathrm{Exp}(\lambda)$, $\ell(\lambda) = n\ln\lambda - \lambda\sum x_i$, yielding $\hat{\lambda}_{\text{MLE}} = 1/\bar{x}$.)*

## 6.7 Confidence Intervals (Z and t)

A $(1 - \alpha)$ **confidence interval (CI)** brackets an unknown parameter $\mu$ using sample data:

| Case | Conditions | $(1 - \alpha)$ Confidence Interval | Critical Value |
| :--- | :--- | :--- | :--- |
| **Z-interval** | $\sigma$ known; Normal data or large $n$ (CLT) | $\bar{x} \pm z_{\alpha/2}\,\frac{\sigma}{\sqrt{n}}$ | $z_{0.025} \approx 1.960$ (95%) |
| **t-interval** | $\sigma$ unknown (use sample SD $s$); Normal data or large $n$ | $\bar{x} \pm t_{\alpha/2,\,n-1}\,\frac{s}{\sqrt{n}}$ | Student's $t$ with $\text{df} = n - 1$ |

**Correct Frequentist Interpretation:** A 95% confidence interval does **not** mean "there is a 95% probability that the fixed constant $\mu$ lies inside this specific interval $[a, b]$." Once computed, $[a, b]$ either contains $\mu$ or it does not. Rather, the *random procedure* covers the true $\mu$ in **95% of repeated independent samples**.

**Sample Size Planning (for margin of error $E$ with known $\sigma$):** Require $z_{\alpha/2}\frac{\sigma}{\sqrt{n}} \le E \implies n \ge \left(\frac{z_{\alpha/2}\sigma}{E}\right)^2$, always rounding **up** to the next integer.

### Solved Example 6: Z-Interval, t-Interval, and Sample Size
1. **95% Z-interval:** Given $\sigma = 12, n = 36, \bar{x} = 104.5$:
   $$\mathrm{ME} = 1.960 \cdot \frac{12}{\sqrt{36}} = 1.960(2) = 3.92 \implies [100.58,\; 108.42].$$
2. **95% t-interval:** Given unknown $\sigma$, $n = 16$, $\bar{x} = 52.4$, $s = 6.0$ ($\text{df} = 15$, $t_{0.025, 15} \approx 2.13145$):
   $$\mathrm{ME} = 2.13145 \cdot \frac{6.0}{\sqrt{16}} = 2.13145(1.5) \approx 3.1972 \implies [49.20,\; 55.60].$$
   *(Notice $t_{0.025, 15} \approx 2.13145 > 1.960$, widening the interval to reflect uncertainty in estimating $\sigma$ by $s$.)*
3. **Sample size:** To shrink the Z-interval margin of error (with $\sigma = 12$, 95% confidence) to $E = 3$:
   $$n \ge \left(\frac{1.960 \times 12}{3}\right)^2 = (7.84)^2 = 61.4656 \implies n = 62 \text{ samples (round up!).}$$

## 6.8 Hypothesis Testing Foundations (NHST)

In Null Hypothesis Significance Testing (NHST), we assess whether observed data casts strong doubt on a default claim:

1. **Null hypothesis ($H_0$):** The status-quo claim containing equality (e.g., $H_0 : \mu = \mu_0$).
2. **Alternative hypothesis ($H_1$ or $H_a$):** What we seek evidence for: two-sided ($\mu \ne \mu_0$) or one-sided ($\mu > \mu_0$ or $\mu < \mu_0$).
3. **Test statistic:** Measures distance from $H_0$ in standard errors, e.g., $Z = \frac{\bar{X} - \mu_0}{\sigma/\sqrt{n}}$ (Z-test, $\sigma$ known) or $T = \frac{\bar{X} - \mu_0}{S/\sqrt{n}}$ (one-sample t-test, $\sigma$ unknown, $\text{df} = n - 1$).
4. **Significance level ($\alpha$):** Pre-chosen cutoff (often $0.05$) for maximum tolerated false-positive rate.
5. **p-value:** Assuming $H_0$ is true, the probability of observing a test statistic *at least as extreme* as the one computed.
   - **Decision rule:** Reject $H_0$ if $p\text{-value} \le \alpha$; otherwise fail to reject $H_0$ (never say "accept $H_0$ as true"!).
   - **Misinterpretation warning:** A p-value is **NOT** $P(H_0 \text{ is true} \mid \text{data})$!

### Type I and Type II Error Matrix

| Decision \ Truth | $H_0$ is **actually True** | $H_0$ is **actually False** |
| :--- | :--- | :--- |
| **Reject $H_0$** | **Type I Error** (False Positive), prob $= \alpha$ | Correct Rejection (**Power** $= 1 - \beta$) |
| **Fail to reject $H_0$** | Correct Retention, prob $= 1 - \alpha$ | **Type II Error** (False Negative), prob $= \beta$ |

Lowering $\alpha$ reduces Type I errors but *increases* $\beta$ (unless sample size $n$ is increased). Also remember **statistical significance $\ne$ practical significance**: with huge $n$, even a tiny meaningless effect can yield $p < 0.001$.

### Solved Example 7: Two-Sided One-Sample Z-Test
A battery manufacturer claims mean lifetime $\mu = 1000$ hours with known $\sigma = 80$ hours. A consumer lab tests $n = 64$ batteries and observes $\bar{x} = 978$ hours. Test at $\alpha = 0.05$.

1. **Hypotheses:** $H_0 : \mu = 1000$ vs. $H_1 : \mu \ne 1000$ (two-sided).
2. **Test statistic:**
   $$z = \frac{978 - 1000}{80 / \sqrt{64}} = \frac{-22}{10} = -2.20.$$
3. **Rejection region ($\alpha = 0.05$):** Reject if $|z| \ge 1.960$. Since $|-2.20| = 2.20 \ge 1.960$, we reject $H_0$.
4. **p-value:**
   $$p = P(|Z| \ge 2.20) = 2\,\Phi(-2.20) \approx 2(0.013903) = 0.0278 \quad (2.8\%).$$
5. **Conclusion:** Since $p = 0.0278 < 0.05$, we reject $H_0$. There is statistically significant evidence that mean battery lifetime differs from 1000 hours. (Notice a 95% Z-CI is $978 \pm 19.6 = [958.4, 997.6]$, which excludes $1000$!)

*(Extensions beyond this chapter, matching MIT 18.05 Units 2 to 4: Bayesian conjugate updating, two-sample t-tests, chi-square goodness-of-fit/independence tests, bootstrapping, and simple/multiple linear regression.)*

## 6.9 Common Mistakes & Pitfalls

1. **Checking factorization without checking support** when testing independence of continuous RVs.
2. **Assuming $\mathrm{Cov}(X, Y) = 0$ implies independence** (remember $Y = X^2$ on $\{-1, 0, 1\}$!).
3. **Using $\sigma$ instead of $\sigma/\sqrt{n}$** in CLT, CIs, and hypothesis tests for $\bar{X}_n$.
4. **Interpreting a 95% CI as a probability about fixed $\mu$, or a p-value as $P(H_0 \mid \text{data})$.**
5. **Using Z instead of t** when $\sigma$ is unknown and $n$ is small.

## 6.10 Quick Self-Check Questions

1. If $\mathrm{Var}(X) = 4, \mathrm{Var}(Y) = 9, \mathrm{Cov}(X, Y) = -2$, find $\mathrm{Var}(X - Y)$.
   - *Answer:* $4 + 9 + 2(1)(-1)(-2) = 13 + 4 = 17$.
2. True or False: "If a 95% CI for $\mu$ is $[12.1, 15.9]$, then $H_0 : \mu = 16$ is rejected at $\alpha = 0.05$ (two-sided)."
   - *Answer:* True (by CI-test duality, values outside the two-sided $(1-\alpha)$ CI are rejected at level $\alpha$, using the same SE).
3. Does the WLLN tell us the *shape* of $\bar{X}_n$?
   - *Answer:* No; WLLN only says $\bar{X}_n$ concentrates around $\mu$. The **CLT** gives the bell-shaped distribution of $\sqrt{n}(\bar{X}_n - \mu)/\sigma$.
