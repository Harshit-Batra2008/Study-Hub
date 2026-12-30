# Study Hub Repository Audit Report

Audit date: 2026-12-30  
Target repository: `C:\Users\Nidhi\Downloads\eeee\study-hub` (`main` at commit `5ad90f4`, clean working tree)  
Scope: Audit only. Zero existing website, note, asset, or git state modifications were performed.  
Companion deliverables: [CONTENT_INVENTORY.md](CONTENT_INVENTORY.md) and [ISSUES_AND_PRIORITIES.md](ISSUES_AND_PRIORITIES.md).

## 1. Executive Summary

Study Hub is structurally healthy as a static, offline-ready GitHub Pages platform: **0 broken internal links**, **0 broken static anchors**, **0 missing favicons**, **0 external CDN/asset dependencies**, **0 trackers**, **0 exposed secrets/API keys**, and **0 direct `<a>` links into `archive/`**. All 29 download links resolve to existing files on disk, and all headline counts on `index.html` match repository totals.

However, the audit uncovered **19 concrete issues** (**0 Critical, 5 High, 8 Medium, 6 Low**) across interactive completeness, Markdown-to-HTML rendering, status clarity, WCAG contrast, cross-site navigation consistency, accessibility, and repo clutter:

1. **Discrete Structures lacks answer reveals on 24 of 25 practice problems** (`subjects/discrete-structures.html` has 1 reveal button vs 18 to 30 on the other four subjects).
2. **Systemic `<ol>` list-splitting bug across all 5 new subject HTML pages**: 99 single-item `<ol>` elements restart numbering at `1.` visually (including `git-github.html` Section 3.5 `git reset` steps, all 30 quiz items in `ai-fluency.html`, and 42 items in `probability-statistics.html`).
3. **Research verification is conflated with content/practice readiness and learning progress**, hiding acknowledged `unresolved.md` gaps and using the ambiguous `"Not in both"` badge for 13 uncovered topics in `dsa-python/index.html`.
4. **Light-mode WCAG AA contrast failure** in `assets/reader.css`: `--accent` (`#B5521F`) on `--accent-soft` (`#F6E4D8`) measures **4.06:1** (below the 4.5:1 threshold for normal text).
5. **Header, branding, and navigation fragmentation** between the 7 v3 pages (`index.html`, `explore-later.html`, `subjects/*.html`) and the 4 legacy pages (`cpp/notes.html` and `dsa-python/*.html`).
6. **Two confirmed Markdown renderer leaks** in rendered HTML: `subjects/ai-fluency.html:549` (raw `**...**`) and `subjects/prompt-engineering.html:218` (mangled inline 5-backtick code span).
7. **275 external links in `cpp/notes.html`** carry `rel="noopener"` without `noreferrer` (every other page uses `rel="noopener noreferrer"`).
8. **319,337 B (9.1% of the repository)** consists of unreferenced legacy assets (`assets/hub.js`, `assets/theme.css`, 3 unused brand SVGs, 3 legacy `data/*` files) and archived drafts inside the GitHub Pages root (`archive/previous-drafts/`).

## 2. Git State & GitHub Pages Compatibility

- **Active branch**: `main` tracking `origin/main` (`https://github.com/Harshit-Batra2008/Study-Hub.git`). Working tree is clean.
- **Other local branch**: `redesign/claude-academy` (not pushed to `origin`).
- **Recent commits**:
  - `5ad90f4`: Research-first Study Hub rebuild: 28 verified chapters, logo, 6-subject focus
  - `7d068a8`: Redesign Study Hub with Claude-inspired theme, library, subject notes, and Live Hub
  - `cf43002`: Initial study hub deploy
- **GitHub Pages readiness**:
  - `.nojekyll` exists (0 B) at repository root, preventing Jekyll from skipping or rewriting folders.
  - Zero filenames contain spaces or URL-special characters (`%`, `#`, `?`, `&`).
  - Missing hygiene files: no `.gitignore`, no `README.md`, and no custom `404.html`.
  - Direct links to `.md` files (`content/*/*.md`, `research/*/*.md`, `cpp/notes.md`, `dsa-python/notes_video*.md`) work on GitHub Pages with `.nojekyll`, but serve raw plain text instead of styled HTML.

## 3. Links, Anchors, Downloads, Security & Privacy

| Check | Result | Evidence |
| --- | --- | --- |
| Broken internal links (11 active HTML pages) | 0 | Every relative `href`/`src` resolves inside repo root |
| Broken static anchors | 0 | Every `#fragment` exists in target HTML `id` set |
| Missing/broken favicons | 0 | All 11 active pages link `assets/favicon.svg` (exists, 414 B) |
| Download links | 29 / 29 valid | 1 in `index.html` (`cpp/notes.md`) + 28 in `subjects/*.html` (`content/*/*.md`) |
| Archive links in active HTML | 0 | No active `<a href>` points into `archive/` (4 plain-text mentions in `explore-later.html`) |
| External CDN/script/stylesheet/img/iframe refs | 0 | Site is 100% self-contained offline |
| Insecure `http://` links | 0 | All 384 unique `(page, tag, url)` external refs use `https://` |
| Trackers / analytics | 0 | No GA, GTM, Mixpanel, Segment, Hotjar, Plausible, or Umami |
| Exposed secrets / tokens | 0 | Zero matches for OpenAI, AWS, GitHub, Google API, Slack, JWT, or private keys |
| External `<a>` `rel` consistency | 275 partial | `cpp/notes.html` has 275 `target="_blank" rel="noopener"` (missing `noreferrer`) and 1 full `noopener noreferrer`. All other 10 active HTML pages use `noopener noreferrer` on 100% of external links. |
| Email-like strings in active corpus | 8 benign | Only `git@github.com` and example `asha.rao@company.example` in Git chapters |

## 4. Content Depth, Explanations & Interactive Quality

All 28 new textbook chapters under `content/*/*.md` are substantial in length (each chapter ranges from 2,336 to 3,423 words; total 6,859 lines, 75,761 words, 488,523 B). No subject chapter is a stub or empty placeholder. However, interactive practice support and Markdown-to-HTML fidelity vary sharply across subjects:

| Subject | Ch. | MD Lines | MD Words | Rendered Words (sum) | Reveal Buttons | Hint Matches | Answer/Sol Matches | Single-Item `<ol>` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Git & GitHub | 6 | 1,525 | 15,224 | 15,331 | 30 | 2 | 30 | 10 |
| Probability & Statistics | 6 | 1,382 | 17,941 | 19,181 | 18 | 0 | 18 | 42 |
| Discrete Structures | 6 | 1,349 | 16,172 | 16,334 | **1** | 3 | **1** | 9 |
| AI Fluency | 5 | 979 | 13,235 | 12,883 | 30 | 0 | 30 | 30 |
| Prompt Engineering | 5 | 1,624 | 13,189 | 12,983 | 25 | 0 | 25 | 8 |

### 4.1 Discrete Structures Interactive Deficit (High)
Across `subjects/discrete-structures.html`:
- `ch-01` (2,544 rendered words): 5 Self-Check items, **1** reveal button, 3 hints.
- `ch-02` (3,049 rendered words): 4 Self-Check items, **0** reveal buttons, 1 hint.
- `ch-03` (2,634 rendered words): 4 Self-Check items, **0** reveal buttons, 0 hints.
- `ch-04` (2,517 rendered words): 4 Self-Check items, **0** reveal buttons, 1 hint.
- `ch-05` (2,498 rendered words): 4 Self-Check items, **0** reveal buttons, 0 hints.
- `ch-06` (3,092 rendered words): 4 Self-Check items, **0** reveal buttons, 1 hint.

Out of 25 practice problems, **24 lack a revealable answer/solution panel**, and **19 lack even a hint**.

### 4.2 Ordered List Splitting Bug (`git-github/02-core-commands.md` Section 3.5 & All 5 Subjects) (High)
- Inspection of `content/git-github/02-core-commands.md` lines 65 to 75 confirms the source Markdown itself is **correctly numbered** `1.`, `2.`, `3.` with indented `- Effect:` sub-bullets.
- The HTML renderer broke those three steps into **three separate `<ol><li>...</li></ol>` blocks** in `subjects/git-github.html` lines 346, 352, and 358, separated by `<ul>` blocks. Every step visually renders as `1.`.
- The exact same renderer bug occurs across **all 5 subject pages**, producing **99 single-item `<ol>` elements** total:
  - `ai-fluency.html`: 30 / 56 `<ol>` (every quiz question restarts at `1.`)
  - `probability-statistics.html`: 42 / 87 `<ol>`
  - `git-github.html`: 10 / 41 `<ol>`
  - `discrete-structures.html`: 9 / 35 `<ol>`
  - `prompt-engineering.html`: 8 / 27 `<ol>`

### 4.3 Other Markdown Renderer Defects (Medium)
- `subjects/ai-fluency.html:549` renders literal asterisks: `<li>**Checking academic/team policy <em>after</em> using AI:** ...</li>`. The inline `*after*` emphasis collided with `**...**` bold parsing.
- `content/prompt-engineering/01-foundations-and-mental-model.md` lines 174 to 181 use a **valid** 4-backtick outer fence wrapping a 3-backtick inner fence (so the source Markdown is not unclosed). However, line 182 contains a 5-backtick inline code span wrapping four backticks, which the HTML generator mangled in `subjects/prompt-engineering.html:218` to: `` (````<code> </code>``<code> </code>````) ``.
- Note on math notation: `subjects/discrete-structures.html` and `subjects/probability-statistics.html` convert LaTeX to offline Unicode `.math-inline` / `.math-block` elements rather than using KaTeX/MathJax. Zero raw `$...$` or LaTeX `\cmd` tokens leaked into rendered body text (the pipe characters in `|A ∪ B|` are intentional set-cardinality bars).

### 4.4 Legacy Sites & Homepage Stat Accuracy
- `index.html` stats accurately match disk counts:
  - C++: 60 chapters, 71 code files in `cpp/code/` (70 `.cpp` + 1 `.sh`), 26 inline `<svg>` diagrams in `cpp/notes.html`.
  - Git & GitHub: 6 chapters, 1,525 lines, 26 unique source URLs in `research/git-github/sources.md`.
  - PnS: 6 chapters, 1,382 lines.
  - Discrete Structures: 6 chapters, 1,349 lines.
  - AI Fluency + Prompt Engineering: 10 chapters, 2,603 lines (979 + 1,624).
- Missing on `index.html`: Card 06 (`AI Fluency & Prompt Engineering`) omits per-subject `data-subj-done` completion counters (`0/5` each), unlike cards 03, 04, and 05.
- `dsa-python/index.html` roadmap breakdown (`data-src`): `v2`: 11, `v1`: 3, `both`: 2, `none`: 13 (total 29). The 13 `none` items display the badge `"Not in both"`, which ambiguously sounds like "in one only" rather than "not covered in either video".

## 5. Misleading Completion & Coverage Indicators

The current badge vocabulary conflates four distinct dimensions:
1. **Research verification status**: Homepage cards 03 to 06 display green `"Verified"` / `"Both Verified"` badges and subject heroes display `"Verified · N topics verified"`. Meanwhile, every subject's `research/*/unresolved.md` documents real source limitations (e.g., HTTP 403 on Harvard Stat 110, unread MIT 6.042J individual PDFs, login-gated DeepLearning.AI notebooks/videos, untested GitHub interactive UI flows, missing college-specific syllabus PDF). Those caveats are tucked inside sidebar `.md` links and never surfaced in the hero status.
2. **Content availability**: Labels like `Notes available`, `External course`, `Practice`, `Examples`, `Revision sheet`, and `Not yet prepared` are not used consistently to describe what each subject actually includes on disk.
3. **Interactive practice readiness**: `discrete-structures.html` carries the same green `"Verified"` badge as `git-github.html` despite having 1/25 answer reveals vs 30/30.
4. **Personal learning progress**: Only `localStorage` dropdowns track chapter completion, with no `Import JSON` UI despite `Export JSON` existing and `index.html:179` stating `"phone/laptop progress stays separate unless exported"`.

## 6. Navigation, Visual Consistency & Branding

| Page Group | Count | Shared `reader.css`/`reader.js` | Stepped Keystone SVG | Skip Link | Mobile Menu | Top Nav Links | Theme Key | Footer Parity |
| --- | ---: | :---: | :---: | :---: | :---: | --- | --- | :---: |
| `index.html`, `explore-later.html`, `subjects/*.html` | 7 | Yes | Yes (`.brand-svg`) | Yes | Yes (`#mobile-nav`) | Full 10-link nav | `color-scheme` | Yes (3-col) |
| `dsa-python/*.html` | 3 | No (inline CSS/JS) | Yes (22x22 inline fill) | No | No | 5-link local nav (`← Study Hub`) | `color-scheme` | No (2-span) |
| `cpp/notes.html` | 1 | No (inline CSS/JS) | **No** (`C++` badge only) | No | No | Single `← Hub` button + Live Hub | `color-scheme` | No (1-line) |

Note: `color-scheme` in `localStorage` is shared cleanly across all 11 active pages. Only `cpp/notes.html` omits the Stepped Keystone SVG mark and uses `← Hub`.

## 7. Unnecessary Active Content & Clutter

| Category | Files | Bytes | Share of Repo | Status |
| --- | ---: | ---: | ---: | --- |
| Unused assets (`assets/hub.js`, `assets/theme.css`, `assets/logo-mark.svg`, `assets/logo-wordmark-dark.svg`, `assets/logo-wordmark-light.svg`) | 5 | 47,231 | 1.3% | Zero active HTML references |
| Legacy data (`data/baseline-inventory.json`, `data/resources-data.js`, `data/resources.json`) | 3 | 87,650 | 2.5% | `resources.json` referenced only by dead `hub.js` and 1 research note |
| Archived drafts (`archive/previous-drafts/*`) | 15 | 184,456 | 5.2% | Unlinked from nav, but published by GitHub Pages |
| **Combined non-active footprint** | **23** | **319,337** | **9.1%** | Out of 3,527,134 B total (173 files) |

Additionally, `assets/logo-concepts.svg` (3,722 B) is linked from the footer of all 7 v3 pages as `"Brand Logo Concepts (SVG)"`, exposing design-process exploration material in production navigation. `explore-later.html` also prints the internal path `archive/previous-drafts/` four times in visible copy.

## 8. Accessibility, Contrast & UX

### 8.1 WCAG 2.1 Color Contrast (`assets/reader.css`)
Calculated luminance ratios for all core foreground/background pairs:
- **Light mode failure**: `--accent` (`#B5521F`) on `--accent-soft` (`#F6E4D8`) = **4.06:1 (FAIL < 4.5:1)**. Used on `.nav-link[aria-current="page"]` (13px), `.badge-accent` (11px), `.ch-nav-btn.is-active` (13px), `.status-select[data-val="in-progress"]` (12.5px), and `.copy-btn:hover` (11.5px).
- **Light mode borderline**: `--accent` (`#B5521F`) on `--bg` (`#F7F3ED`) = **4.53:1** (barely passes AA).
- All other checked pairs in light mode (`--text-muted` 5.73 to 6.81:1) and all checked pairs in dark mode (`--accent` 5.76 to 6.92:1, `--text-muted` 5.52 to 6.69:1) pass WCAG AA.

### 8.2 Semantic HTML, ARIA & Headings
- All 5 `subjects/*.html` pages have 1 `<h1>`, zero skipped heading levels, labeled `.status-select` controls (100% labeled), and properly wired `.reveal-btn` (`aria-expanded` + `aria-controls`).
- **Missing `aria-live` / `role="status"`**: None of the 5 `subjects/*.html` pages announce search result counts on `[data-search-banner]` to screen readers.
- **Missing `scope` on `<th>`**: Zero `<th scope="...">` attributes across all tables on all 11 active pages.
- **Skipped heading levels**:
  - `cpp/notes.html`: 9 occurrences (`h2 -> h4`)
  - `dsa-python/dsa_video1.html`: 2 occurrences (`h2 -> h4`)
  - `explore-later.html`: 1 occurrence (`h1 -> h3`, jumping directly into footer column headings)
- **Skip links**: Present on the 7 v3 pages; missing on `cpp/notes.html` and all 3 `dsa-python/*.html` pages.

### 8.3 Search-Within-Notes & Mobile Drawer UX (`assets/reader.js`)
- Search filters whole `.chapter-article` blocks via `textContent.toLowerCase().includes(q)`. It does **not** highlight matching text, does **not** jump to matching headings, and does **not** debounce keystrokes on 150 to 215 KB documents.
- Clicking a chapter button silently clears `searchInput.value`.
- No `Escape` key handler exists to close the mobile nav drawer, close the mobile sidebar drawer, or clear search.
- Mobile drawers do not trap focus or restore focus to the toggle button on close.
- `assets/reader.css` uses modern CSS features (`@container scroll-state(stuck: top)`, `light-dark()`, `interpolate-size: allow-keywords`, `:root:has(...)`) with no explicit fallback declarations for older browsers.
