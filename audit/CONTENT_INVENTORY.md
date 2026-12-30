# Study Hub Content Inventory

Generated directly from repository state on disk (`C:\Users\Nidhi\Downloads\eeee\study-hub`, commit `5ad90f4`). Audit-only snapshot; no source files were modified.

## 1. Directory Summary

| Directory | Files | Bytes | Lines | Words | Primary Role |
| --- | ---: | ---: | ---: | ---: | --- |
| `(root)` | 3 | 22,629 | 341 | 1,518 | Homepage, Explore Later, GitHub Pages config |
| `subjects` | 5 | 868,805 | 6,223 | 83,485 | 5 rendered interactive subject reader HTML pages |
| `content` | 28 | 488,523 | 6,859 | 75,761 | 28 primary Markdown textbook chapters |
| `research` | 20 | 169,371 | 1,101 | 23,265 | 20 research ledgers, notes, checklists, and gap logs |
| `cpp` | 73 | 835,202 | 10,039 | 82,428 | Preserved C++ course site, Markdown notes, and 71 code files |
| `dsa-python` | 17 | 786,274 | 13,943 | 77,737 | Preserved Python DSA hub, 2 video sites, notes, 12 .py files |
| `assets` | 9 | 84,224 | 2,315 | 8,584 | Active reader CSS/JS/favicon + 5 unused/design files |
| `data` | 3 | 87,650 | 1,433 | 6,406 | 3 legacy JSON/JS files (not used by active HTML) |
| `archive` | 15 | 184,456 | 2,322 | 17,405 | 15 previous redesign drafts inside GitHub Pages root |
| **Total** | **173** | **3,527,134** | **44,576** | **376,589** | Excludes `.git/` and this `audit/` output |

## 2. Active Subject Interactive & Structural Metrics

| Page | Ch. | MD Lines | MD Words | Reveal Btns | Hint Matches | Answer/Sol Matches | Single-Item `<ol>` | External Links | `rel` Status |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `subjects/git-github.html` | 6 | 1525 | 15224 | 30 | 2 | 30 | 10 | 4 | 4 `noopener noreferrer` |
| `subjects/probability-statistics.html` | 6 | 1382 | 17941 | 18 | 0 | 18 | 42 | 4 | 4 `noopener noreferrer` |
| `subjects/discrete-structures.html` | 6 | 1349 | 16172 | 1 | 3 | 1 | 9 | 4 | 4 `noopener noreferrer` |
| `subjects/ai-fluency.html` | 5 | 979 | 13235 | 30 | 0 | 30 | 30 | 19 | 19 `noopener noreferrer` |
| `subjects/prompt-engineering.html` | 5 | 1624 | 13189 | 25 | 0 | 25 | 8 | 37 | 37 `noopener noreferrer` |
| `cpp/notes.html` | 60 | 4205 | 26500 | 0 | 0 | 1 | 0 | 276 | 275 `noopener` only, 1 full |
| `dsa-python/dsa_video1.html` | 2 | 545 | 4596 | 12 | 12 | 12 | 0 | 154 | 154 `noopener noreferrer` |
| `dsa-python/dsa_video2.html` | 7 | 2651 | 19028 | 19 | 8 | 19 | 0 | 123 | 123 `noopener noreferrer` |
| `dsa-python/index.html` | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 `noopener noreferrer` |

Note on `dsa-python/index.html` roadmap breakdown (`data-src`): {'v2': 11, 'both': 2, 'none': 13, 'v1': 3}. Total = 29 topics, with 13 marked `'Not in both'` (actually covered in neither video).

## 3. Complete File-by-File Inventory (173 Files)

| Path | Bytes | Lines | Words | Role | Status | Notes |
| --- | ---: | ---: | ---: | --- | --- | --- |
| `.nojekyll` | 0 | 0 | 0 | Config | Active | Disables Jekyll on GitHub Pages |
| `archive/previous-drafts/ai-academy.html` | 25,376 | 286 | 2,224 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/developer-essentials.html` | 33,578 | 361 | 2,748 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/dsa-overview.html` | 14,290 | 172 | 1,163 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/library.html` | 12,289 | 207 | 756 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/mathematics.html` | 35,234 | 372 | 3,026 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/ai-fluency-context.md` | 4,096 | 53 | 585 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/cpp-python-quickref.md` | 2,072 | 31 | 323 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/discrete-mathematics.md` | 5,738 | 97 | 888 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/git-github.md` | 4,568 | 87 | 714 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/http-apis-testing.md` | 4,013 | 86 | 583 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/linux-terminal.md` | 3,188 | 63 | 512 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/probability-statistics.md` | 6,137 | 90 | 947 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/notes/prompt-engineering.md` | 4,010 | 65 | 556 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/programming.html` | 17,329 | 188 | 1,360 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `archive/previous-drafts/web-development.html` | 12,538 | 164 | 1,020 | Archive | Archived (Publicly Served) | Previous redesign draft; unlinked from nav but inside Pages root |
| `assets/favicon.svg` | 414 | 7 | 40 | Asset (SVG) | Active | Favicon linked by all 11 active HTML pages |
| `assets/hub.js` | 22,225 | 496 | 2,161 | Asset (Legacy) | Unused / Clutter | Previous redesign asset; zero references in active HTML |
| `assets/logo-concepts.svg` | 3,722 | 49 | 320 | Asset (SVG) | Design Artefact (Linked) | Logo exploration sheet linked in production footers |
| `assets/logo-mark.svg` | 411 | 6 | 39 | Asset (SVG) | Unused / Clutter | Standalone brand SVG; pages inline the mark directly |
| `assets/logo-wordmark-dark.svg` | 613 | 9 | 54 | Asset (SVG) | Unused / Clutter | Standalone brand SVG; pages inline the mark directly |
| `assets/logo-wordmark-light.svg` | 613 | 9 | 54 | Asset (SVG) | Unused / Clutter | Standalone brand SVG; pages inline the mark directly |
| `assets/reader.css` | 20,979 | 497 | 2,378 | Asset (CSS) | Active | Shared stylesheet for index, explore-later, and 5 subject readers |
| `assets/reader.js` | 11,878 | 282 | 1,170 | Asset (JS) | Active | Shared runtime for theme, nav, search, quiz reveals, progress |
| `assets/theme.css` | 23,369 | 960 | 2,368 | Asset (Legacy) | Unused / Clutter | Previous redesign asset; zero references in active HTML |
| `content/ai-fluency/01-ai-and-llm-foundations.md` | 18,489 | 203 | 2,716 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/ai-fluency/02-capabilities-limitations-and-hallucinations.md` | 18,178 | 197 | 2,691 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/ai-fluency/03-safety-privacy-and-responsible-use.md` | 18,629 | 185 | 2,612 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/ai-fluency/04-effective-collaboration-and-4d-framework.md` | 18,649 | 198 | 2,689 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/ai-fluency/05-ai-for-learning-and-programming.md` | 16,490 | 196 | 2,527 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/01-logic-and-quantifiers.md` | 14,422 | 237 | 2,805 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/02-proof-techniques.md` | 15,324 | 225 | 2,875 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/03-sets-and-relations.md` | 15,257 | 243 | 2,629 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/04-functions-and-cardinality.md` | 13,863 | 201 | 2,412 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/05-combinatorics-and-recurrences.md` | 13,403 | 206 | 2,336 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/discrete-structures/06-graphs-trees-and-modular-arithmetic.md` | 16,840 | 237 | 3,115 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/01-foundations-and-setup.md` | 18,030 | 257 | 2,598 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/02-core-commands.md` | 16,724 | 251 | 2,569 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/03-branches-and-merging.md` | 14,990 | 273 | 2,354 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/04-remotes-and-github.md` | 17,614 | 246 | 2,523 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/05-workflows-and-recovery.md` | 15,865 | 236 | 2,373 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/git-github/06-advanced-foundations-and-cheatsheet.md` | 17,525 | 262 | 2,807 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/01-probability-foundations.md` | 19,966 | 275 | 3,252 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/02-counting-and-combinatorics.md` | 16,115 | 214 | 2,470 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/03-random-variables-and-moments.md` | 18,077 | 225 | 2,929 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/04-discrete-distributions.md` | 20,206 | 217 | 3,190 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/05-continuous-distributions.md` | 16,974 | 187 | 2,677 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/probability-statistics/06-joint-distributions-and-statistics.md` | 22,537 | 264 | 3,423 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/prompt-engineering/01-foundations-and-mental-model.md` | 18,776 | 272 | 2,700 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/prompt-engineering/02-core-techniques.md` | 21,022 | 397 | 2,975 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/prompt-engineering/03-advanced-practical-techniques.md` | 19,984 | 246 | 2,680 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/prompt-engineering/04-practical-applications.md` | 17,425 | 348 | 2,471 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `content/prompt-engineering/05-prompt-library-and-cheatsheet.md` | 17,149 | 361 | 2,363 | Source Notes | Active (Download) | Primary Markdown chapter backing subjects/*.html |
| `cpp/code/ch01_hello_world.cpp` | 235 | 13 | 35 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch01_windows_compiler_setup.sh` | 244 | 8 | 34 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch02_variables_types.cpp` | 925 | 41 | 154 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch03_const_circumference.cpp` | 365 | 16 | 58 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch04_namespaces.cpp` | 274 | 19 | 50 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch04_using_specific.cpp` | 159 | 11 | 24 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch05_typedef_using.cpp` | 361 | 19 | 49 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch06_arithmetic_operators.cpp` | 695 | 33 | 117 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch07_type_conversion.cpp` | 423 | 19 | 69 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch08_user_input.cpp` | 342 | 17 | 53 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch09_math_functions.cpp` | 329 | 21 | 59 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch10_hypotenuse.cpp` | 435 | 26 | 73 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch11_if_statements.cpp` | 476 | 23 | 82 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch12_switch_grade.cpp` | 692 | 29 | 87 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch12_switch_month.cpp` | 1,264 | 50 | 155 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch13_calculator.cpp` | 1,043 | 45 | 129 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch14_ternary_operator.cpp` | 407 | 15 | 71 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch15_logical_operators.cpp` | 681 | 34 | 106 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch16_temp_conversion.cpp` | 879 | 34 | 132 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch17_string_methods.cpp` | 641 | 28 | 86 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch18_while_loop.cpp` | 401 | 19 | 58 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch19_do_while_loop.cpp` | 226 | 14 | 37 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch20_for_loop.cpp` | 304 | 17 | 59 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch21_break_continue.cpp` | 279 | 13 | 50 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch22_nested_count.cpp` | 204 | 12 | 39 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch22_rectangle.cpp` | 454 | 25 | 71 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch23_random_dice.cpp` | 304 | 17 | 52 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch24_random_event.cpp` | 609 | 28 | 73 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch25_number_guessing.cpp` | 681 | 32 | 94 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch26_functions.cpp` | 524 | 21 | 83 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch27_return_math.cpp` | 435 | 23 | 64 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch27_return_string.cpp` | 429 | 18 | 50 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch28_overloaded.cpp` | 586 | 26 | 74 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch29_scope.cpp` | 312 | 18 | 53 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch30_banking.cpp` | 1,986 | 82 | 225 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch31_rock_paper_scissors.cpp` | 2,331 | 100 | 268 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch32_arrays.cpp` | 616 | 25 | 83 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch33_sizeof.cpp` | 680 | 22 | 90 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch34_iterate_array.cpp` | 423 | 18 | 61 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch35_foreach.cpp` | 346 | 18 | 48 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch36_pass_array.cpp` | 442 | 23 | 65 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch37_search_int.cpp` | 710 | 32 | 116 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch37_search_string.cpp` | 787 | 33 | 111 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch38_bubble_sort.cpp` | 635 | 30 | 108 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch39_fill.cpp` | 410 | 18 | 62 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch40_fill_user_input.cpp` | 587 | 27 | 90 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch41_2d_arrays.cpp` | 493 | 21 | 66 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch42_quiz_game.cpp` | 1,665 | 54 | 211 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch43_memory_addresses.cpp` | 223 | 13 | 35 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch44_pass_by_value_vs_ref.cpp` | 356 | 22 | 57 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch45_const_parameters.cpp` | 420 | 19 | 63 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch46_luhn_validator.cpp` | 994 | 47 | 150 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch47_pointers.cpp` | 456 | 19 | 61 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch48_null_pointers.cpp` | 304 | 17 | 44 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch49_tic_tac_toe.cpp` | 4,033 | 118 | 594 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch50_dynamic_int.cpp` | 223 | 15 | 37 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch50_dynamic_memory.cpp` | 460 | 25 | 78 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch51_recursion_factorial.cpp` | 434 | 26 | 74 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch51_recursion_walk.cpp` | 209 | 15 | 32 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch52_function_templates.cpp` | 291 | 15 | 52 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch53_structs.cpp` | 745 | 35 | 89 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch54_pass_structs.cpp` | 716 | 42 | 89 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch55_enums.cpp` | 841 | 41 | 97 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch56_oop_car.cpp` | 614 | 34 | 79 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch56_oop_human.cpp` | 924 | 48 | 107 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch57_constructors_car.cpp` | 650 | 26 | 87 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch57_constructors_student.cpp` | 658 | 26 | 87 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch58_constructor_overloading.cpp` | 572 | 30 | 60 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch59_getters_setters.cpp` | 643 | 34 | 73 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch60_inheritance_animals.cpp` | 553 | 39 | 81 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/code/ch60_inheritance_shapes.cpp` | 818 | 42 | 123 | Code Example | Active (Reference) | C++ course runnable source file |
| `cpp/notes.html` | 602,996 | 3,799 | 49,595 | Active Page | Active (Legacy UI) | Preserved 60-chapter C++ study site (inline CSS/JS, 26 SVGs) |
| `cpp/notes.md` | 187,340 | 4,205 | 26,500 | Source Notes | Active (Download) | Plain Markdown backup of C++ course notes |
| `data/baseline-inventory.json` | 23,204 | 474 | 702 | Data (Legacy) | Unused / Clutter | Zero references in active HTML/JS |
| `data/resources-data.js` | 28,962 | 1 | 2,803 | Data (Legacy) | Unused / Clutter | Zero references in active HTML/JS |
| `data/resources.json` | 35,484 | 958 | 2,901 | Data (Legacy) | Unused / Clutter | Only referenced by dead assets/hub.js and 1 research mention |
| `dsa-python/code/video1/01_user_database_brute.py` | 2,851 | 87 | 278 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video1/02_binary_tree.py` | 4,542 | 144 | 517 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video1/03_bst_and_treemap.py` | 6,590 | 222 | 799 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video1/04_hash_tables.py` | 4,478 | 134 | 502 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/01_dynamic_array_meralist.py` | 2,723 | 137 | 325 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/02_linked_list.py` | 11,189 | 379 | 1,302 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/03_stack_linked_list.py` | 4,612 | 211 | 505 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/04_stack_array.py` | 1,660 | 63 | 186 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/05_queue_linked_list.py` | 3,345 | 136 | 334 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/06_hashing_linear_probing.py` | 2,996 | 107 | 327 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/07_hashing_chaining.py` | 4,981 | 246 | 564 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/code/video2/08_searching_sorting.py` | 7,368 | 214 | 872 | Code Example | Active (Reference) | Python DSA runnable source file |
| `dsa-python/dsa_video1.html` | 152,685 | 2,276 | 12,196 | Active Page | Active (Legacy UI) | Preserved Python DSA video study site (inline CSS/JS) |
| `dsa-python/dsa_video2.html` | 332,090 | 4,833 | 28,066 | Active Page | Active (Legacy UI) | Preserved Python DSA video study site (inline CSS/JS) |
| `dsa-python/index.html` | 84,003 | 1,558 | 7,340 | Active Page | Active (Legacy UI) | Python DSA hub, 29-topic roadmap, 24 LeetCode patterns |
| `dsa-python/notes_video1.md` | 33,444 | 545 | 4,596 | Source Notes | Active (Linked) | Plain Markdown backup of DSA video notes |
| `dsa-python/notes_video2.md` | 126,717 | 2,651 | 19,028 | Source Notes | Active (Linked) | Plain Markdown backup of DSA video notes |
| `explore-later.html` | 8,053 | 119 | 521 | Active Page | Active | Parked future topics table |
| `index.html` | 14,576 | 222 | 997 | Active Page | Active | Homepage / 6-subject launcher and progress dashboard |
| `research/ai-fluency/checklist.md` | 7,161 | 47 | 941 | Research Artefact | Active (Linked) | Topic-by-topic verification checklist |
| `research/ai-fluency/research-notes.md` | 12,070 | 96 | 1,595 | Research Artefact | Active (Linked) | Research synthesis notes |
| `research/ai-fluency/sources.md` | 8,564 | 21 | 1,119 | Research Artefact | Active (Linked) | Source ledger linked from subject sidebar and homepage |
| `research/ai-fluency/unresolved.md` | 3,948 | 28 | 542 | Research Artefact | Active (Linked) | Known source gaps and unverified boundaries |
| `research/discrete-structures/checklist.md` | 6,978 | 68 | 1,184 | Research Artefact | Active (Linked) | Topic-by-topic verification checklist |
| `research/discrete-structures/research-notes.md` | 9,361 | 66 | 1,456 | Research Artefact | Active (Linked) | Research synthesis notes |
| `research/discrete-structures/sources.md` | 8,344 | 25 | 980 | Research Artefact | Active (Linked) | Source ledger linked from subject sidebar and homepage |
| `research/discrete-structures/unresolved.md` | 3,657 | 27 | 499 | Research Artefact | Active (Linked) | Known source gaps and unverified boundaries |
| `research/git-github/checklist.md` | 9,865 | 114 | 1,319 | Research Artefact | Active (Linked) | Topic-by-topic verification checklist |
| `research/git-github/research-notes.md` | 11,650 | 106 | 1,806 | Research Artefact | Active (Linked) | Research synthesis notes |
| `research/git-github/sources.md` | 11,239 | 33 | 1,444 | Research Artefact | Active (Linked) | Source ledger linked from subject sidebar and homepage |
| `research/git-github/unresolved.md` | 4,176 | 23 | 559 | Research Artefact | Active (Linked) | Known source gaps and unverified boundaries |
| `research/probability-statistics/checklist.md` | 7,889 | 59 | 1,178 | Research Artefact | Active (Linked) | Topic-by-topic verification checklist |
| `research/probability-statistics/research-notes.md` | 9,394 | 87 | 1,485 | Research Artefact | Active (Linked) | Research synthesis notes |
| `research/probability-statistics/sources.md` | 7,826 | 37 | 1,046 | Research Artefact | Active (Linked) | Source ledger linked from subject sidebar and homepage |
| `research/probability-statistics/unresolved.md` | 4,660 | 41 | 658 | Research Artefact | Active (Linked) | Known source gaps and unverified boundaries |
| `research/prompt-engineering/checklist.md` | 9,534 | 90 | 1,366 | Research Artefact | Active (Linked) | Topic-by-topic verification checklist |
| `research/prompt-engineering/research-notes.md` | 15,722 | 95 | 2,029 | Research Artefact | Active (Linked) | Research synthesis notes |
| `research/prompt-engineering/sources.md` | 11,829 | 19 | 1,327 | Research Artefact | Active (Linked) | Source ledger linked from subject sidebar and homepage |
| `research/prompt-engineering/unresolved.md` | 5,504 | 19 | 732 | Research Artefact | Active (Linked) | Known source gaps and unverified boundaries |
| `subjects/ai-fluency.html` | 139,982 | 969 | 14,190 | Active Page | Active (Minor render bug) | Rendered 5-chapter reader for AI Fluency |
| `subjects/discrete-structures.html` | 191,875 | 1,171 | 17,850 | Active Page | Active (Gap: 1/25 reveals) | Rendered 6-chapter reader for Discrete Structures |
| `subjects/git-github.html` | 168,324 | 1,338 | 15,820 | Active Page | Active (List numbering bug) | Rendered 6-chapter reader for Git & GitHub |
| `subjects/probability-statistics.html` | 216,661 | 1,424 | 21,366 | Active Page | Active (List numbering bug) | Rendered 6-chapter reader for Probability & Statistics |
| `subjects/prompt-engineering.html` | 151,963 | 1,321 | 14,259 | Active Page | Active (Minor render bug) | Rendered 5-chapter reader for Prompt Engineering |
