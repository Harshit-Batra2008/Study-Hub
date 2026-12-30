# Discrete Structures - Unresolved Items & Source Gaps

1. **College-specific syllabus PDF missing**
   - No institutional syllabus PDF exists in this workspace. Chapter order, depth, notation preferences (for example, whether `0 \in \mathbb{N}` or `1 \in \mathbb{N}`, and whether Boolean Algebra / K-maps or Finite Automata / Algebraic Structures such as groups and rings are examinable) must be checked against the user's actual course syllabus when available.

2. **MIT 6.042J individual chapter PDFs not directly read**
   - We inspected the MIT Open Learning Library overview (`2T2019`), MIT OCW Fall 2010 homepage, Syllabus, Calendar, and Readings index (all HTTP 200).
   - Individual PDFs for *Mathematics for Computer Science* (Chapters 1-7, 9-20) were **not** downloaded or parsed line-by-line. Note also that MIT OCW explicitly states **Chapter 8 (State machines) is not available on MIT OCW**.

3. **DMOI3 sections listed in TOC but not fetched/read**
   - `sec_counting-binom.html` (1.2 Binomial Coefficients), `sec_comb-proofs.html` (1.4 Combinatorial Proofs), `sec_stars-and-bars.html` (1.5 Stars and Bars), `sec_coloring.html` (4.4 Coloring), `sec_matchings.html` (4.6 Matching in Bipartite Graphs), and `sec_addtops-genfun.html` (5.1 Generating Functions) were verified as links in the TOC (`frontmatter.html`) but not fetched individually. Only the 15 sections recorded in `sources.md` were fetched and inspected.

4. **Topics not covered in DMOI3 (verified via other standard CS DS sources only)**
   - **Relations, equivalence classes, partitions, posets, Hasse diagrams, and topological sort**: Absent from DMOI3; drafted from standard university CS Discrete Structures curriculum aligned with MIT 6.042J Lecture 11 / Chapter 7 topic listing.
   - **Full predicate logic, nested quantifiers, and inference rules beyond Modus Ponens**: DMOI3 3.1 explicitly notes full predicate logic is beyond its scope.
   - **Function composition, inverse-iff-bijective proof, floor/ceiling identities, and Cantor diagonalization**: Not fully treated in DMOI3 0.4; aligned with MIT 6.042J Ch. 11 & Ch. 13 topic listings and standard university CS DS proofs.
   - **Master Theorem, Extended Euclidean Algorithm, Bézout's identity, modular inverse, Fermat's Little Theorem**: DMOI3 5.2 covers divisibility, remainder classes, and congruence modulo `n` (mentioning the Euclidean algorithm briefly) but does not prove Fermat's Little Theorem or cover formal modular inverses.
   - **Boolean Algebra & Karnaugh Maps**: Included as a clearly marked brief extension unit in Chapter 6; not listed in either DMOI3 or the MIT 6.042J Fall 2010 calendar.

5. **Standard commercial textbooks not consulted directly**
   - Kenneth H. Rosen (*Discrete Mathematics and Its Applications*) and Susanna S. Epp (*Discrete Mathematics with Applications*) are common college references, but are not open-access and were not accessed.

6. **Common exam extensions not yet drafted into separate chapters**
   - Algebraic structures (semigroups, monoids, groups, subgroups, Lagrange's theorem), graph coloring / chromatic polynomials, Dijkstra / Prim / Kruskal worked algorithm traces, generating functions, and finite state machines / regular expressions are outside the 6-chapter core set and can be added if the college syllabus requires them.

7. **Hub integration & editorial verification pending**
   - Chapters are drafted in `content/discrete-structures/` with checklist status `Notes drafted`. Wiring into Study Hub HTML navigation, rendering LaTeX checks in the browser UI, and peer/editorial verification against `notes/discrete-mathematics.md` remain to be done.
