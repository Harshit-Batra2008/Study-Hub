# Probability & Statistics (PnS): Topic Checklist

> **Status Policy:** Core topics verified by Independent Technical & QA Review (Agents 6 & 8) on 2026-12-30. Optional/deferred extension overview rows remain flagged as `Notes drafted (optional extension)`. Study Hub HTML publishing and college-syllabus PDF diffing remain downstream tasks.

| # | Chapter | Topic / Subtopic | Source Mapping | Status |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `01-probability-foundations.md` | Experiments, sample spaces (finite/infinite/continuous), events | STAT 414 L01-L02; MIT 18.05 C2 | Verified |
| 2 | `01-probability-foundations.md` | Set operations, partitions, De Morgan's laws | STAT 414 L02; B&H Ch. 1 | Verified |
| 3 | `01-probability-foundations.md` | Kolmogorov axioms & proofs of derived properties | STAT 414 L02 (`Def. 2.3`); MIT 18.05 C2 | Verified |
| 4 | `01-probability-foundations.md` | Classical equally likely outcomes & failure traps | STAT 414 L02-L03; MIT 18.05 C2 | Verified |
| 5 | `01-probability-foundations.md` | Conditional probability & multiplication/chain rule | STAT 414 L04; MIT 18.05 C3 | Verified |
| 6 | `01-probability-foundations.md` | Independence (pairwise vs mutual) & vs mutual exclusivity | STAT 414 L05; B&H Ch. 2 | Verified |
| 7 | `01-probability-foundations.md` | Law of Total Probability & Bayes' Theorem (base-rate, spam, Monty Hall) | STAT 414 L06; MIT 18.05 C3 | Verified |
| 8 | `02-counting-and-combinatorics.md` | Multiplication, addition, and complement principles | STAT 414 L03; MIT 18.05 C1 | Verified |
| 9 | `02-counting-and-combinatorics.md` | Permutations (distinct, k-permutations, repeated/multinomial, circular) | STAT 414 L03; MIT 18.05 C1 | Verified |
| 10 | `02-counting-and-combinatorics.md` | Combinations, Pascal's identity, Vandermonde, Binomial Theorem | STAT 414 L03; B&H Ch. 1 | Verified |
| 11 | `02-counting-and-combinatorics.md` | Stars and bars (non-negative and positive integer solutions) | B&H Ch. 1; standard CS PnS | Verified |
| 12 | `02-counting-and-combinatorics.md` | Sampling with vs without replacement (2x2 table) & decision tree | STAT 414 L03; MIT 18.05 C1 | Verified |
| 13 | `02-counting-and-combinatorics.md` | Birthday paradox, poker hands, hashing collision preview | MIT 18.05 Studio 1; B&H Ch. 1 | Verified |
| 14 | `03-random-variables-and-moments.md` | Discrete vs continuous RVs, PMF, PDF (`P(X=x)=0`, `f(x)>1`) | STAT 414 L07, L14; MIT 18.05 C4-C5 | Verified |
| 15 | `03-random-variables-and-moments.md` | CDF properties & proofs, quantiles/median | STAT 414 L07, L14; MIT 18.05 C5 | Verified |
| 16 | `03-random-variables-and-moments.md` | Expectation, LOTUS, existence caveats | STAT 414 L08, L14; B&H Ch. 4 | Verified |
| 17 | `03-random-variables-and-moments.md` | Linearity of expectation & indicator RVs (hat-check, coupon collector) | B&H Ch. 4; MIT 18.05 C4 | Verified |
| 18 | `03-random-variables-and-moments.md` | Variance, SD, shortcut formula proof, affine scaling | STAT 414 L08; MIT 18.05 C5a | Verified |
| 19 | `03-random-variables-and-moments.md` | Markov's & Chebyshev's inequalities (full proofs + worked comparison) | B&H Ch. 10; standard CS PnS | Verified |
| 20 | `03-random-variables-and-moments.md` | Raw/central moments, skewness/kurtosis intuition, MGF intro | STAT 414 L09; B&H Ch. 6 | Verified |
| 21 | `04-discrete-distributions.md` | Bernoulli(`p`) | STAT 414 L10; MIT 18.05 C4 | Verified |
| 22 | `04-discrete-distributions.md` | Binomial(`n, p`) (BINS, PMF, moments via indicators, additivity) | STAT 414 L10; MIT 18.05 C4 | Verified |
| 23 | `04-discrete-distributions.md` | Geometric(`p`) (both conventions, series proof, memorylessness) | STAT 414 L11; B&H Ch. 3 | Verified |
| 24 | `04-discrete-distributions.md` | Negative Binomial(`r, p`) (concise, both conventions) | STAT 414 L11; B&H Ch. 3 | Verified |
| 25 | `04-discrete-distributions.md` | Hypergeometric(`N, K, n`) (FPC, Binomial limit) | STAT 414 L07; B&H Ch. 3 | Verified |
| 26 | `04-discrete-distributions.md` | Poisson(`lambda`) & Poisson approximation to Binomial (derivation + Ex.) | STAT 414 L12; MIT 18.05 C4 | Verified |
| 27 | `04-discrete-distributions.md` | Comparison table & how to distinguish similar discrete distributions | Cross-source synthesis | Verified |
| 28 | `05-continuous-distributions.md` | Uniform(`a, b`) (PDF, CDF, mean/var derivations, MGF) | STAT 414 L14; MIT 18.05 C5c | Verified |
| 29 | `05-continuous-distributions.md` | Exponential(`lambda` vs `theta`), memorylessness, Poisson link, min | STAT 414 L15; MIT 18.05 C5c; B&H Ch. 5 | Verified |
| 30 | `05-continuous-distributions.md` | Normal(`mu, sigma^2`), Z-score, 68-95-99.7 rule, sum of Normals | STAT 414 L16; MIT 18.05 C5c | Verified |
| 31 | `05-continuous-distributions.md` | Normal approximation to Binomial/Poisson + continuity correction | STAT 414 L28 | Verified |
| 32 | `05-continuous-distributions.md` | Extensions overview: Gamma, Chi-Square, Student's t, F/Beta | STAT 414 L15, L23, L26 (flagged) | Notes drafted (optional extension) |
| 33 | `06-joint-distributions-and-statistics.md` | Joint PMF/PDF, marginals, conditionals, conditional expectation | STAT 414 L17, L19-L20; MIT 18.05 C7a | Verified |
| 34 | `06-joint-distributions-and-statistics.md` | Independence of RVs & triangular support counterexample | STAT 414 L17, L20; MIT 18.05 C7a | Verified |
| 35 | `06-joint-distributions-and-statistics.md` | Covariance, correlation (`-1 <= rho <= 1` proof), zero cov != indep | STAT 414 L18; MIT 18.05 C7b | Verified |
| 36 | `06-joint-distributions-and-statistics.md` | `Var(X + Y)` proof & linear combinations | STAT 414 L24 | Verified |
| 37 | `06-joint-distributions-and-statistics.md` | Transformations: linear & CDF method (`Y = g(X)`), 1D Jacobian | STAT 414 L22; B&H Ch. 8 | Verified |
| 38 | `06-joint-distributions-and-statistics.md` | Sampling distributions (`E[Xbar]`, `Var(Xbar)`, Bessel's `n-1` proof) | STAT 414 L24, L26; MIT 18.05 | Verified |
| 39 | `06-joint-distributions-and-statistics.md` | Weak Law of Large Numbers (proof via Chebyshev) | MIT 18.05 C6b; B&H Ch. 10 | Verified |
| 40 | `06-joint-distributions-and-statistics.md` | Central Limit Theorem + worked numerical examples | STAT 414 L27; MIT 18.05 C6b | Verified |
| 41 | `06-joint-distributions-and-statistics.md` | Point estimation (bias, MSE, consistency), likelihood vs prob, MLE | MIT 18.05 C10a-b | Verified |
| 42 | `06-joint-distributions-and-statistics.md` | Confidence intervals (Z and t), sample size calculation | MIT 18.05 C22-C23 | Verified |
| 43 | `06-joint-distributions-and-statistics.md` | Hypothesis testing (NHST, p-value, Type I/II errors, Z-test example) | MIT 18.05 C17-C18 | Verified |

## Technical Review Sign-Off

- **Reviewer:** Independent Technical & QA Reviewer (Agents 6 & 8), 2026-12-30
- **Verdict:** **PASS** (0 blocking technical errors)
- **Counts:** 42 topics `Verified`, 1 topic kept `Notes drafted (optional extension)` (Row 32: Gamma/Chi-Square/t/F/Beta overview); 2 minor issues found and fixed directly:
  1. `04-discrete-distributions.md:67`: Corrected `scipy.stats.geom` mapping per official `docs.scipy.org` (`loc=0` default is Convention A, `k >= 1`; Convention B requires `loc=-1`).
  2. `04-discrete-distributions.md:125`: Wording fix (`As n = N` -> `When n = N`).
- **Automated Checks:** 6 chapters, 1,382 lines / 17,941 words; 0 em-dashes, 0 en-dashes, balanced `$` and `$$` delimiters; all Python numerical spot-checks passed with 0 mismatches (including medical Bayes 1+2 tests, birthday paradox table, `Bin(12,0.15)`, `Pois(5)` vs `Bin(100,0.05)`, `N(72,64)`, `Bin(100,0.5)` CC, `Pois(25)` CC, CLT, `t_{0.025,15}` CI via Simpson's rule, Z-test p-value).
- **Remaining caveats (logged honestly):** Harvard Stat 110 HTTP 403 WAF block, Google Drive PDF viewer shell, missing college-specific syllabus PDF, offline HTML renderer verification pending.
