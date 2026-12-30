# Probability & Statistics (PnS): Synthesized Research Notes

> Compiled from Penn State STAT 414 (Lessons 02-28), MIT 18.05 OCW (Spring 2022 Syllabus, Calendar, Classes), Blitzstein & Hwang 2nd ed. TOC, and existing Study Hub notes (`notes/probability-statistics.md`).

## 1. Curriculum Mapping Across Primary Sources

| Study Hub Chapter | Penn State STAT 414 | MIT 18.05 (Spring 2022) | Blitzstein & Hwang (2nd ed.) |
| :--- | :--- | :--- | :--- |
| `01-probability-foundations.md` | L01, L02, L04, L05, L06 | Classes 2, 3 | Ch. 1 (axioms/events), Ch. 2 (conditional/Bayes) |
| `02-counting-and-combinatorics.md` | L03 | Class 1, Studio 1 (Birthday) | Ch. 1 (counting, sampling) |
| `03-random-variables-and-moments.md` | L07, L08, L09, L14 (expectation/CDF) | Classes 4, 5a, 6a | Ch. 3, Ch. 4, Ch. 6 (moments/MGFs), Ch. 10 (inequalities) |
| `04-discrete-distributions.md` | L07 (Hypergeom), L10, L11, L12 | Class 4, Studio 2 | Ch. 3 (stories, PMFs), Ch. 4 |
| `05-continuous-distributions.md` | L14, L15, L16, L28 | Classes 5b, 5c, 5d | Ch. 5, Ch. 13 (Poisson process preview) |
| `06-joint-distributions-and-statistics.md` | L17, L18, L19, L20, L22, L26, L27 | Classes 6b, 7, 10, 17-18, 22-23 | Ch. 7, Ch. 8, Ch. 9 (cond. exp.), Ch. 10 (LLN/CLT) |

Notice the complementary strengths:
- **Penn State STAT 414** gives rigorous probability-theory definitions, proofs, MGFs, bivariate distributions, transformations, and discrete approximations, **but does not cover inferential statistics** (MLE, confidence intervals, hypothesis testing).
- **MIT 18.05** bridges probability directly into **statistical inference** (likelihood vs probability, MLE, NHST, p-values, z/t-tests, confidence intervals, and Bayesian updating).
- **Blitzstein & Hwang** contributes intuitive distribution "stories", indicator random variables, and strong emphasis on convention clarity.

## 2. Critical Cross-Source Notation & Convention Differences

These differences frequently cause exam errors when students mix lecture slides, textbooks, and online solutions. All chapters in `content/probability-statistics/` explicitly flag them.

### 2.1 Geometric Distribution (Two Competing Conventions!)
| Convention | Variable Meaning | Support | PMF | CDF | $E[X]$ | $\mathrm{Var}(X)$ | Used By |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Trials including 1st success** | Total trials until 1st success | $\{1, 2, 3, \dots\}$ | $(1-p)^{x-1}p$ | $1 - (1-p)^x$ | $1/p$ | $(1-p)/p^2$ | PSU STAT 414 (`Def. 11.1`), Study Hub `notes/probability-statistics.md`, B&H "First Success" $\mathrm{FS}(p)$ |
| **Failures before 1st success** | Failures strictly before 1st success | $\{0, 1, 2, \dots\}$ | $(1-p)^k p$ | $1 - (1-p)^{k+1}$ | $(1-p)/p$ | $(1-p)/p^2$ | Blitzstein & Hwang $\mathrm{Geom}(p)$, Python `scipy.stats` (`loc=0`), R `dgeom` |

- **Conversion:** If $X$ counts total trials and $Y$ counts failures before success, then $X = Y + 1$. Notice **variance is identical** under both conventions because adding a constant $+1$ does not change variance.
- **Memorylessness form shift:** $P(X > s + t \mid X > s) = P(X > t)$ holds for $s, t \in \{0, 1, 2, \dots\}$ under Convention A, while under Convention B the standard discrete memorylessness is $P(Y \ge s + t \mid Y \ge s) = P(Y \ge t)$.

### 2.2 Negative Binomial Distribution (Same Dual Convention)
- **PSU STAT 414 (`Def. 11.2`):** $X =$ number of trials until the $r$-th success, support $\{r, r+1, \dots\}$, PMF $\binom{x-1}{r-1} p^r (1-p)^{x-r}$, $E[X] = r/p$, $\mathrm{Var}(X) = r(1-p)/p^2$.
- **Failures convention (e.g., B&H, R `dnbinom`):** $Y = X - r =$ number of failures before the $r$-th success, support $\{0, 1, 2, \dots\}$, PMF $\binom{y+r-1}{r-1} p^r (1-p)^y$, $E[Y] = r(1-p)/p$, $\mathrm{Var}(Y) = r(1-p)/p^2$.

### 2.3 Exponential & Gamma Parameterization (Rate vs Scale!)
| Parameterization | Parameter | PDF ($x \ge 0$) | CDF ($x \ge 0$) | Mean | Variance | Used By |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Rate** ($\lambda > 0$) | Events per unit time | $\lambda e^{-\lambda x}$ | $1 - e^{-\lambda x}$ | $1/\lambda$ | $1/\lambda^2$ | Study Hub, MIT 18.05, B&H, R `rexp` |
| **Scale** ($\theta = 1/\lambda > 0$) | Mean waiting time | $\frac{1}{\theta} e^{-x/\theta}$ | $1 - e^{-x/\theta}$ | $\theta$ | $\theta^2$ | PSU STAT 414 (`Def. 15.1`), `scipy.stats.expon(scale=theta)` |

- **Study Hub Standard:** Use **rate** $\lambda$ as primary notation (matching Poisson rate $\lambda$ and existing Study Hub notes), while explicitly noting PSU STAT 414's scale parameter $\theta = 1/\lambda$ wherever Exponential/Gamma appear.

### 2.4 Normal Approximation to Binomial Rule of Thumb
- **PSU STAT 414 (`Lesson28.html`):** States $np \ge 5$ and $n(1-p) \ge 5$ as "sufficiently large" (with continuity correction).
- **Many engineering/intro-stats textbooks:** Use the stricter threshold $np \ge 10$ and $n(1-p) \ge 10$ (especially when omitting continuity correction or when $p$ is far from $0.5$).
- **Study Hub recommendation:** Quote both rules, always apply the $\pm 0.5$ continuity correction for moderate $n$, and mention that Poisson approximation is better when $n$ is large and $p$ is very small.

### 2.5 Poisson Approximation to Binomial Rule of Thumb
- Derived rigorously as the limit $n \to \infty$, $p \to 0$ with $np = \lambda$ fixed.
- PSU STAT 414 (`Ex. 12.3`) demonstrates $n = 100, p = 0.05 \implies \lambda = 5$, yielding exact Binomial $P(X \le 3) = 0.25784$ vs Poisson $0.26503$.
- Common engineering rules of thumb: $n \ge 20, p \le 0.05$ (or stricter $n \ge 100, p \le 0.01$ / $np \le 10$ for tighter accuracy).

### 2.6 CLT Sample-Size Guideline
- Exact normality holds for **any** $n \ge 1$ if the underlying population $X_i$ is already Normal.
- PSU STAT 414 (`Lesson27.html`) notes $n \ge 25$ or $30$ for skewed distributions. Severely skewed or heavy-tailed distributions may need much larger $n$; Cauchy has no finite mean so CLT does not apply at all.

### 2.7 Sample Space & Set Symbols
- PSU STAT 414 uses bold $\mathbf{S}$ for sample space, $f(x)$ for both PMF and PDF, and $\subset$ for subset.
- Standard CS/math texts (and B&H) often use $\Omega$ or $S$ for sample space, $p(x)$ or $p_X(x)$ for PMF vs $f(x)$ or $f_X(x)$ for PDF, and $\subseteq$ for subset.
- Study Hub chapters use $S$ (noting $\Omega$ as an alias), $p(x)$ for PMF, and $f(x)$ for PDF so discrete and continuous objects stay visually distinct.

### 2.8 Probability vs Likelihood
- Highlighted explicitly in MIT 18.05 Class 10b: $P(\text{data} \mid \theta)$ views the data as random with parameter $\theta$ fixed (sums/integrates to 1 over data); the likelihood function $L(\theta; \text{data})$ uses the same formula viewed as a function of $\theta$ with observed data fixed (need **not** sum or integrate to 1 over $\theta$).

### 2.9 Sample Variance Divisor ($n-1$ vs $N$)
- Population variance $\sigma^2$ averages squared deviations from true $\mu$ (dividing by $N$).
- Unbiased sample variance $S^2 = \frac{1}{n-1}\sum_{i=1}^n (X_i - \bar{X})^2$ divides by $n - 1$ (Bessel's correction) because $\bar{X}$ is estimated from the same sample, losing 1 degree of freedom and otherwise underestimating $\sigma^2$ by a factor of $\frac{n-1}{n}$.

### 2.10 MGF Existence & Definition
- PSU STAT 414 (`Def. 9.1`) requires $M_X(t) = E[e^{tX}]$ to be finite on an open interval $(-h, h)$ around $t = 0$ for some $h > 0$ (not merely at $t = 0$, where $M_X(0) = 1$ trivially).

## 3. Key Theorems & Assumptions to Emphasize in Chapters

1. **Kolmogorov Axioms**: Only require non-negativity, normalization, and countable additivity on pairwise disjoint sets. All other rules (complement, monotonicity, inclusion-exclusion, Boole's union bound) follow deductively.
2. **Equally Likely Outcomes**: $P(A) = |A|/|S|$ holds **only** when elementary outcomes are symmetric and equally likely. Classic trap: two-dice sums are not uniform on $\{2, \dots, 12\}$.
3. **Mutual Exclusivity vs Independence**: Non-trivial mutually exclusive events ($P(A) > 0, P(B) > 0, A \cap B = \emptyset$) are **always dependent** because $P(A \cap B) = 0 \ne P(A)P(B)$.
4. **Pairwise vs Mutual Independence**: Pairwise independence of 3+ events does not imply mutual independence (two fair coin flips counterexample).
5. **Linearity of Expectation**: $E[aX + bY + c] = aE[X] + bE[Y] + c$ holds **without independence**. Indicator variables exploit this directly.
6. **Additivity of Variance**: $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ holds only when $\mathrm{Cov}(X, Y) = 0$ (for example, independent RVs). In general, add $2\,\mathrm{Cov}(X, Y)$.
7. **Continuous Single-Point Zero Probability**: $P(X = x) = 0$ does not mean "impossible"; it reflects zero width of a single point. Similarly, $f(x) > 1$ is valid whenever the integral over the whole support equals 1.
8. **Zero Covariance != Independence**: $\rho_{XY} = 0$ rules out only *linear* dependence (counterexample: $X \in \{-1, 0, 1\}$ uniform, $Y = X^2$).
9. **Frequentist CI & p-value Misinterpretations**:
   - A 95% confidence interval does **not** mean "there is a 95% probability the fixed true $\mu$ is in this computed interval"; rather, 95% of similarly constructed intervals across repeated samples cover $\mu$.
   - A p-value is **not** $P(H_0 \text{ is true} \mid \text{data})$; it is $P(\text{data at least as extreme} \mid H_0 \text{ is true})$.
