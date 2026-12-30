# Probability & Statistics (PnS): Unresolved Items & Scope Gaps

## 1. Blocked or Indirectly Accessible Primary Sources

1. **Harvard Stat 110 Homepage (`https://stat110.hsites.harvard.edu/`)**
   - Status during verification (2026-12-30): **HTTP 403 Forbidden** (`Access Denied`, Akamai EdgeSuite WAF reference `#18.4a4ad217.1798614429.e193a8a`).
   - Action taken: Did not attempt to bypass the WAF and did not claim to have read the page. Logged honestly as blocked for automated HTTP clients; still works as an external browser link for human learners.
2. **Blitzstein & Hwang Companion Redirect (`https://probabilitybook.net/`)**
   - Status: HTTP 301 redirect to `https://drive.google.com/file/d/1VmkAAGOYCTORq1wxSQqy255qLJjTNvBI/edit` (Google Drive PDF viewer shell, HTTP 200 OK).
   - Limitation: Direct HTML/PDF table-of-contents parsing from Google Drive was not performed. The 2nd edition chapter list (Chapters 1-13 and Appendices A-C) was verified via a secondary catalog listing (Perlego) returned by web search.
3. **MIT 18.05 Individual Reading PDFs**
   - Status: Course home, syllabus, calendar, and class-index HTML pages were fetched and inspected (HTTP 200 OK). The combined Probability and Statistics reading PDF URLs returned HTTP 200 OK on HEAD checks.
   - Limitation: Full binary PDF text inside MIT 18.05's lecture packets was not extracted locally. All technical definitions and derivations were cross-verified primarily against Penn State STAT 414 HTML lesson text, standard probability theorems, and Python checks.
4. **Legacy URLs Encountered During Probing**
   - MIT 18.05 `/pages/calendar-and-readings/` and `/pages/readings/` return HTTP 404; active URLs are `/pages/calendar/` and `/pages/classes-reading-and-in-class-materials/`.
   - Penn State STAT 414 `/stat414/lesson/N` returns the 122,404-byte homepage shell; active Quarto pages are `/stat414/LessonNN.html`.

## 2. Missing User-Specific College Syllabus

- **No college syllabus PDF or course outline** was supplied in the workspace.
- These chapters cover the standard undergraduate Engineering / Computer Science Probability & Statistics syllabus, aligned with MIT 18.05, Penn State STAT 414, and Blitzstein & Hwang.
- Once the user supplies their specific college syllabus, topics should be checked for extra exam requirements (for example: engineering reliability/Weibull, queueing theory, ANOVA tables, chi-square goodness-of-fit/independence tests, or stochastic processes).

## 3. Advanced or Extended Topics Flagged (Kept Concise or Deferred)

| Topic | Why Flagged | Current Treatment |
| :--- | :--- | :--- |
| Gamma, Beta, Chi-Square, Student's t, F distributions | Often part of a second unit or Mathematical Statistics course | Concise overview table in Chapter 5 (Extensions section); `t` used operationally in Chapter 6 CIs. |
| Bivariate Normal Distribution | Requires matrix algebra / quadratic forms | Deferred; mentioned as pointer alongside joint distributions in Chapter 6. |
| 2D Jacobian Change-of-Variables | Multivariable calculus heavy (STAT 414 L23) | Deferred; 1D CDF method and 1D Jacobian covered in Chapter 6. |
| MGF Uniqueness & CLT Proof via Characteristic/MGF Functions | Uses complex analysis or advanced real analysis | Theorem stated clearly with intuition; full proof deferred. |
| Strong Law of Large Numbers (SLLN) | Measure-theoretic almost-sure convergence | WLLN proved fully via Chebyshev; SLLN noted as stronger variant. |
| Bayesian Updating with Continuous / Conjugate Priors | Major MIT 18.05 Unit 2 focus; varies by college syllabus | Discrete Bayes' Theorem thoroughly covered in Chapter 1; continuous/conjugate priors deferred. |
| Two-Sample t-Tests, Chi-Square Tests, ANOVA, Bootstrapping | Second-half applied statistics topics (MIT 18.05 C18-C19, C24) | Brief pointers in Chapter 6; full dedicated chapters not yet written. |
| Simple & Multiple Linear Regression | Often a separate chapter or ML prerequisite (MIT 18.05 C26) | Deferred for a dedicated regression/ML module. |
| Markov Chains, MCMC & Poisson Processes | Blitzstein & Hwang Ch. 11-13; usually a follow-up course | Poisson process arrival-time connection covered in Chapter 5; Markov chains deferred. |

## 4. Downstream Verification Pending

- **Student's t critical value (`t_{0.025, 15}`):** Verified numerically in Python via composite Simpson's rule integration of the Student's t PDF (`2.131450`).
- **Editorial / Rendering Audit:** Chapters still require integration into the Study Hub HTML renderer, independent review by a verifier, and visual inspection before moving checklist items from `Notes drafted` to `Verified` / `Published`.
