# Study Hub Issues and Priorities

Audit date: 2026-12-30  
Repository state: `main` at commit `5ad90f4` (audit only; no fixes applied yet).

## Severity Summary

| Severity | Count | Issue IDs |
| --- | ---: | --- |
| Critical | 0 | None (0 broken links, 0 secrets, 0 trackers, 0 CDNs, 0 archive links) |
| High | 5 | H-01, H-02, H-03, H-04, H-05 |
| Medium | 8 | M-01, M-02, M-03, M-04, M-05, M-06, M-07, M-08 |
| Low | 6 | L-01, L-02, L-03, L-04, L-05, L-06 |
| **Total** | **19** | |

---

## High Priority (5)

### H-01: Discrete Structures missing 24 of 25 Self-Check answer reveals
- **Location**: `subjects/discrete-structures.html` (`ch-01` to `ch-06` Self-Check sections, lines 227, 414, 595, 766, 938, 1123) and backing files `content/discrete-structures/01-logic-and-quantifiers.md` through `06-graphs-trees-and-modular-arithmetic.md`.
- **Description**: Only 1 reveal button exists across the entire 6-chapter subject (`ch-01`: 1/5, `ch-02`: 0/4, `ch-03`: 0/4, `ch-04`: 0/4, `ch-05`: 0/4, `ch-06`: 0/4). Only 3 hints appear across all 25 problems. By contrast, Git & GitHub has 30 reveals, AI Fluency 30, Prompt Engineering 25, and PnS 18.
- **Why it is a problem**: Learners revising Discrete Structures cannot check solutions or verify proofs for 96% of the practice problems, making the page substantially weaker than the other four subjects.
- **Proposed fix**: Add concise, verified `Answer:` / `Solution:` blocks (and hints where helpful) for all 24 remaining problems in `content/discrete-structures/*.md`, then rebuild `subjects/discrete-structures.html` so each renders inside a `.quiz-rev` reveal panel.
- **Verification method**: Re-run HTML check confirming 25 `.reveal-btn` elements (`ch-01`: 5, `ch-02` to `ch-06`: 4 each), all with matching `aria-controls` panel IDs and mathematically checked solutions.

### H-02: Systemic Markdown-to-HTML `<ol>` list-splitting bug (99 single-item lists)
- **Location**: All 5 subject pages:
  - `subjects/probability-statistics.html`: 42 single-item `<ol>` out of 87
  - `subjects/ai-fluency.html`: 30 single-item `<ol>` out of 56 (all quiz questions)
  - `subjects/git-github.html`: 10 single-item `<ol>` out of 41 (includes Section 3.5 `git reset` steps at lines 346, 352, 358)
  - `subjects/discrete-structures.html`: 9 single-item `<ol>` out of 35
  - `subjects/prompt-engineering.html`: 8 single-item `<ol>` out of 27
- **Description**: Source Markdown files (such as `content/git-github/02-core-commands.md` lines 65 to 75) have valid `1.`, `2.`, `3.` numbering. However, the build converter closes and reopens `<ol>` whenever an indented sub-bullet, paragraph, code block, or quiz panel intervenes, causing browsers to display `1.`, `1.`, `1.` instead of `1.`, `2.`, `3.`.
- **Why it is a problem**: Sequential procedures (like `git reset`'s ordered three-step model) and numbered quizzes lose their real step numbers, creating confusion during learning and exam revision.
- **Proposed fix**: Replace the custom line-by-line list parser with a proper CommonMark-compliant converter (or emit `<ol start="N">` / keep nested `<ul>`, `<p>`, `<div class="code-wrap">`, and `.quiz-rev` inside the parent `<li>`) and regenerate all 5 `subjects/*.html` pages.
- **Verification method**: Parse every `<ol>` in `subjects/*.html` and confirm sequential step lists and quiz lists render inside a single `<ol>` (zero unintended single-item `<ol>` fragments for multi-step procedures).

### H-03: Status indicators conflate research verification, content availability, practice readiness, and learning progress
- **Location**: `index.html` (cards 03 to 06 badges at lines 104, 115, 126, 137), `subjects/*.html` hero badges, and `dsa-python/index.html` (13 roadmap items with `data-src="none"` labeled `"Not in both"`).
- **Description**: Green `"Verified"` / `"Both Verified"` badges imply complete readiness across every dimension, even though `research/*/unresolved.md` logs genuine source gaps (e.g., HTTP 403 on Harvard Stat 110, unread MIT 6.042J PDFs, login-gated DeepLearning.AI lessons, missing college syllabus PDF) and `discrete-structures.html` lacks 24/25 answer reveals. In `dsa-python/index.html`, `"Not in both"` ambiguously describes topics missing from both videos.
- **Why it is a problem**: Students cannot tell at a glance what is fully verified vs partially sourced, what has interactive practice vs notes only, or what is actually uncovered in the Python DSA roadmap.
- **Proposed fix**: Separate badges into distinct facets: (1) Source/Research status (`Sources checked, gaps logged`), (2) Content type (`Notes available`, `Practice`, `Examples`, `Revision sheet`, `External course`, `Not yet prepared`), and (3) Personal progress (`X/Y done`). Rename `"Not in both"` in `dsa-python/index.html` to `"Not covered"`.
- **Verification method**: Visually inspect `index.html`, all 5 `subjects/*.html` heroes, and `dsa-python/index.html` roadmap filters to confirm each dimension uses its own distinct label and badge style.

### H-04: Light-mode WCAG AA contrast failure on `--accent` over `--accent-soft`
- **Location**: `assets/reader.css` lines 19 and 22 (`--accent: #B5521F` on `--accent-soft: #F6E4D8`), affecting `.nav-link[aria-current="page"]`, `.badge-accent`, `.ch-nav-btn.is-active`, `.status-select[data-val="in-progress"]`, and `.copy-btn:hover`.
- **Description**: Calculated WCAG 2.1 luminance contrast ratio is **4.06:1**, below the **4.5:1** minimum for normal and small text (11px to 13px). Note `--accent` on `--bg` (`#F7F3ED`) is also tight at **4.53:1**.
- **Why it is a problem**: Small active navigation labels, badges, and buttons are harder to read in light mode and fail WCAG 2.1 AA accessibility checks.
- **Proposed fix**: Darken light-mode `--accent` slightly (for example, `#9F4314` or `#9A3F12`) or lighten `--accent-soft` (for example, `#FAF0E9`) so `--accent` on `--accent-soft`, `--bg`, and `--surface` all achieve at least 4.8:1.
- **Verification method**: Re-run the luminance contrast formula across every foreground/background token pair in both light and dark modes and confirm all body/small text pairs pass >= 4.5:1.

### H-05: Navigation, branding, and layout fragmentation on legacy pages
- **Location**: `cpp/notes.html` (lines 968 to 980, footer), `dsa-python/index.html` (lines 1178 to 1196, footer), `dsa-python/dsa_video1.html` (lines 911 to 930), `dsa-python/dsa_video2.html` (lines 911 to 928).
- **Description**: `cpp/notes.html` omits the Stepped Keystone inline SVG brand mark, shows only a `← Hub` button instead of the Study Hub nav bar, lacks a skip link and mobile menu toggle, and uses a 1-line footer. The 3 `dsa-python/*.html` pages include the SVG mark inline (`22x22`) but also lack skip links, mobile menu toggles, the full 10-link nav, and the 3-column footer.
- **Why it is a problem**: Jumping between C++, Python DSA, and the 5 new subjects feels like leaving Study Hub for separate sites, and keyboard users lose skip-link navigation on the largest pages.
- **Proposed fix**: Add a lightweight, consistent Study Hub header bar (with Stepped Keystone SVG, skip link, mobile menu or compact links back to all 6 areas) and consistent footer parity across `cpp/notes.html` and `dsa-python/*.html` without altering the preserved course body notes or `localStorage` keys.
- **Verification method**: Inspect all 11 active pages side-by-side at desktop and mobile widths, confirming every page has the SVG mark, skip link, consistent theme toggle, and working links back to Home and sibling subjects.

---

## Medium Priority (8)

### M-01: Unrendered raw Markdown bold syntax in AI Fluency
- **Location**: `subjects/ai-fluency.html:549`.
- **Description**: Output renders literal `**` around a list item lead-in: `<li>**Checking academic/team policy <em>after</em> using AI:** ...</li>`.
- **Why it is a problem**: Visible Markdown syntax leaks into production reading copy and undermines polish.
- **Proposed fix**: Fix the bold/italic nesting order in the Markdown-to-HTML converter (parse `**...**` cleanly with nested `*...*`) and regenerate `subjects/ai-fluency.html`.
- **Verification method**: Regex scan all `subjects/*.html` body text (excluding `<pre>`/`<code>`/`<script>`/`<style>`) for `**` and confirm 0 hits.

### M-02: Mangled inline 5-backtick code span in Prompt Engineering
- **Location**: `subjects/prompt-engineering.html:218` (generated from `content/prompt-engineering/01-foundations-and-mental-model.md:182`).
- **Description**: The valid 5-backtick inline span wrapping four backticks rendered as `` (````<code> </code>``<code> </code>````) ``. (Note: lines 174 to 181 in the Markdown file are a valid 4-backtick outer fence wrapping a 3-backtick inner fence.)
- **Why it is a problem**: The tip explaining how to escape triple backticks is itself broken, confusing readers trying to follow the delimiter advice.
- **Proposed fix**: Support variable-length inline backtick spans in the converter (or replace with clean HTML `<code>&#96;&#96;&#96;&#96;</code>`) and regenerate `subjects/prompt-engineering.html`.
- **Verification method**: Inspect `subjects/prompt-engineering.html:218` and confirm 0 raw backtick artifacts outside `<pre>`/`<code>`.

### M-03: 275 external links in `cpp/notes.html` missing `noreferrer`
- **Location**: `cpp/notes.html` (275 of 276 external `target="_blank"` anchors; only line 975 includes `rel="noopener noreferrer"`).
- **Description**: External YouTube links use `rel="noopener"` without `noreferrer`, inconsistent with all other 10 active HTML pages (which use `rel="noopener noreferrer"` on 100% of external links).
- **Why it is a problem**: Inconsistent outbound privacy/security posture across the site.
- **Proposed fix**: Update `rel="noopener"` to `rel="noopener noreferrer"` on all 275 external `target="_blank"` anchors in `cpp/notes.html`.
- **Verification method**: Re-run the HTML link attribute audit and confirm 0 external `target="_blank"` links across all 11 active pages lack either `noopener` or `noreferrer`.

### M-04: Unused legacy assets, data files, and publicly served archive drafts (9.1% of repo)
- **Location**:
  - Unused assets (47,231 B): `assets/hub.js`, `assets/theme.css`, `assets/logo-mark.svg`, `assets/logo-wordmark-dark.svg`, `assets/logo-wordmark-light.svg`
  - Legacy data (87,650 B): `data/baseline-inventory.json`, `data/resources-data.js`, `data/resources.json` (only referenced by dead `assets/hub.js` and 1 research mention)
  - Archived drafts inside Pages root (184,456 B): `archive/previous-drafts/*` (15 files)
  - Design sheet in production footer: `assets/logo-concepts.svg` (3,722 B)
- **Description**: 23 non-active files occupy 319,337 B (9.1% of the 3,527,134 B repo). Because `archive/` sits inside the GitHub Pages published root, all 7 old HTML drafts remain publicly accessible by direct URL.
- **Why it is a problem**: Adds maintenance confusion, risks accidental editing or linking of stale drafts, and exposes internal design-exploration artefacts in production footers.
- **Proposed fix**: Confirm git history preserves the old drafts, then remove or relocate `archive/`, unused `assets/*`, and legacy `data/*` outside the published root (or into a separate branch/tag). Remove `"Brand Logo Concepts (SVG)"` from production footers (keeping `assets/favicon.svg` and the inline mark).
- **Verification method**: After cleanup, re-run the link and asset reference check to confirm 0 broken links and 0 unreferenced files under `assets/` and `data/`.

### M-05: In-notes search and mobile drawer UX gaps in `assets/reader.js`
- **Location**: `assets/reader.js` lines 30 to 51, 145, 187 to 223.
- **Description**:
  - Search filters entire `.chapter-article` blocks without highlighting match terms or jumping to matching headings.
  - Search input is not debounced and `[data-search-banner]` has no `role="status"` / `aria-live="polite"`.
  - Switching chapters silently wipes `searchInput.value`.
  - No `Escape` key handler closes mobile nav/sidebar drawers or clears search, and drawers lack focus trap/restore.
- **Why it is a problem**: Searching across 150 to 215 KB of notes only narrows down to whole chapters, and keyboard/screen-reader users lack announcements and smooth drawer dismissal.
- **Proposed fix**: Add `role="status" aria-live="polite"` to `[data-search-banner]`, debounce input (~120 ms), add match count + snippet/highlight or jump links, preserve/clear search explicitly, add `Escape` handling, and return focus to the toggle button when closing drawers.
- **Verification method**: Test in browser with keyboard only (`Tab`, `Enter`, `Escape`) and verify screen-reader status region updates on search queries.

### M-06: Progress Export has no matching Import control
- **Location**: `index.html` lines 168 and 179; `assets/reader.js` lines 258 to 279.
- **Description**: `Export JSON` downloads `study-hub-progress.json`, and `index.html:179` tells users `"phone/laptop progress stays separate unless exported"`, yet there is no `Import JSON` button to restore exported progress on another device.
- **Why it is a problem**: Exporting without importing leaves cross-device backup/restore incomplete.
- **Proposed fix**: Add an `Import JSON` button (`<input type="file" accept="application/json">`) with schema validation for `chapters`, `dsaRoadmap`, and `cppReviewed` keys, updating `localStorage` and calling `syncProgressUI()`.
- **Verification method**: Export JSON, reset progress, import the exported JSON, and verify all 4 homepage counters restore accurately.

### M-07: Homepage card 06 omits chapter completion counters
- **Location**: `index.html:140`.
- **Description**: Cards 03 (`git-github`), 04 (`probability-statistics`), and 05 (`discrete-structures`) show live `data-subj-done` counters (`0/6 done`), whereas card 06 (`AI Fluency & Prompt Engineering`) shows no completion counters for `ai-fluency` (`0/5`) or `prompt-engineering` (`0/5`).
- **Why it is a problem**: Inconsistent progress visibility for 10 of the 28 new chapters.
- **Proposed fix**: Add `<span data-subj-done="ai-fluency">0</span>/5` and `<span data-subj-done="prompt-engineering">0</span>/5` to card 06 (which `assets/reader.js` lines 107 to 111 already supports automatically).
- **Verification method**: Mark chapters complete in both subjects and verify card 06 updates dynamically on `index.html`.

### M-08: Table `scope` attributes and heading-level skips on legacy/explore pages
- **Location**:
  - Zero `<th scope="...">` attributes on all tables across all 11 active pages.
  - Skipped heading levels: `cpp/notes.html` (9 `h2->h4`), `dsa-python/dsa_video1.html` (2 `h2->h4`), `explore-later.html` (1 `h1->h3` jumping into footer `<h3>`).
- **Why it is a problem**: Screen-reader users navigating tables and heading outlines encounter missing header associations and broken hierarchy.
- **Proposed fix**: Add `scope="col"` to table header cells across `subjects/*.html`, `explore-later.html`, `cpp/notes.html`, and `dsa-python/*.html`. Change footer headings or add an `<h2>` on `explore-later.html`, and normalize `h2->h4` skips to `h3` where structurally appropriate.
- **Verification method**: Re-run HTML parser check confirming 0 skipped heading levels and 100% of table `<thead> <th>` elements carry `scope="col"`.

---

## Low Priority (6)

### L-01: Missing `.gitignore`, `README.md`, and `404.html`
- **Location**: Repository root `C:\Users\Nidhi\Downloads\eeee\study-hub\`.
- **Description**: Root contains only `.nojekyll`, `index.html`, and `explore-later.html`.
- **Why it is a problem**: No repository overview/build instructions, no OS/editor ignore rules (`.DS_Store`, `Thumbs.db`), and broken URLs on GitHub Pages fall back to GitHub's generic 404.
- **Proposed fix**: Add a concise `README.md`, `.gitignore`, and a themed `404.html` linking back to `index.html`.
- **Verification method**: Confirm all three files exist at repo root and `404.html` passes the link/favicon/a11y checks.

### L-02: Raw `.md` links on GitHub Pages serve plain text
- **Location**: `index.html` (`cpp/notes.md`, `research/*/sources.md`), `subjects/*.html` (sidebar links to `research/*/*.md` and chapter downloads to `content/*/*.md`), `dsa-python/dsa_video*.html` (`notes_video*.md`).
- **Description**: With `.nojekyll` enabled, browsers render `.md` files as raw unstyled text or trigger a download.
- **Why it is a problem**: Reader-facing links to `sources.md` and `unresolved.md` lose Study Hub styling and navigation when opened directly.
- **Proposed fix**: Keep `download` attribute on backup `.md` files, and consider generating styled HTML wrappers for `research/*/sources.md` and `unresolved.md` (or clearly marking links as `"Raw Markdown"`).
- **Verification method**: Confirm all research/source links clearly indicate format or render inside styled HTML.

### L-03: Internal directory path exposed in `explore-later.html`
- **Location**: `explore-later.html` lines 70 and 72 (4 mentions of `archive/previous-drafts/`).
- **Description**: User-facing table notes cite internal filesystem archive paths.
- **Why it is a problem**: Minor UX polish issue; becomes a stale reference if `archive/` is moved or removed under M-04.
- **Proposed fix**: Replace internal path references with plain wording (e.g., `"Earlier draft archived from active site."`).
- **Verification method**: Confirm 0 mentions of `archive/` or `previous-drafts` in active HTML pages.

### L-04: Modern CSS features used without older-browser fallbacks
- **Location**: `assets/reader.css` lines 8, 10 to 36, 42 to 43, 83 (`interpolate-size: allow-keywords`, `light-dark()`, `:root:has(...)`, `@container scroll-state(stuck: top)`).
- **Description**: Features are valid in current Chromium browsers but lack fallback rules for older Safari/Firefox builds.
- **Why it is a problem**: Potential degraded border/shadow or theme styling on older browsers.
- **Proposed fix**: Add basic static fallback color defaults before `light-dark()` declarations if broader browser compatibility is desired.
- **Verification method**: Test site rendering in current Chrome, Firefox, and Safari (or verify fallback declarations via CSS lint).

### L-05: Heavy inline `style="..."` usage in legacy pages
- **Location**: `cpp/notes.html` (17 inline styles, 602,996 B), `dsa-python/dsa_video1.html` (23), `dsa-python/dsa_video2.html` (83), `dsa-python/index.html` (35). (By contrast, all 5 `subjects/*.html` pages have 0 inline styles.)
- **Description**: Legacy single-file pages mix significant inline styling with large embedded `<style>` blocks.
- **Why it is a problem**: Harder to maintain and theme consistently during future updates.
- **Proposed fix**: Opportunistically extract repeated inline styles into utility classes if those pages are touched for H-05.
- **Verification method**: Confirm reduced inline style counts without visual regression.

### L-06: Stale local branch `redesign/claude-academy`
- **Location**: Local git repo (`git branch -a`).
- **Description**: Branch `redesign/claude-academy` remains locally alongside `main`.
- **Why it is a problem**: Minor repo housekeeping ambiguity.
- **Proposed fix**: Verify whether all desired commits are on `main` or tagged, then remove or leave documented (do not delete without user confirmation).
- **Verification method**: Run `git branch -vv` and `git log main..redesign/claude-academy` before deciding.
