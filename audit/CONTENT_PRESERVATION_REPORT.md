# Content Preservation & C++/Python Verification Report

**Target:** Study Hub (`C:\Users\Nidhi\Downloads\eeee\study-hub`)
**Branch Audited:** `main` (`5ad90f4`)
**Mode:** Audit & verify only (no existing source or HTML files modified)
**Toolchain Verified Locally:**
- `g++`: `C:\msys64\ucrt64\bin\g++.EXE` (`GCC 16.1.0`, MSYS2 `ucrt64`)
- `python`: `C:\Users\Nidhi\AppData\Local\antigravity\python\fe0e87e65fead2c2\python.exe` (`Python 3.13.18`)

---

## Executive Summary

| Track | Files on Disk | Git `main` Preservation | Compile / Syntax | Runtime Execution | Key Findings |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **C++ (`cpp/`)** | 72 non-HTML + 1 HTML (`notes.html`) | 71 byte-identical, 1 CRLF-only (`cpp/notes.md`), **0 content diffs** | **70/70** `.cpp` pass `g++ -std=c++17 -Wall -Wextra -fsyntax-only` (**63 clean, 7 warned [20 warnings], 0 errors**) | **48/48** non-interactive `.cpp` link+run `rc=0`; **22** interactive (`cin`/`getline`) not fed stdin in this audit; **1** `.sh` non-C++ | Multi-char literal inaccuracy (`notes.md` L173/L244, `notes.html` L1068/L1113); HTML warning badges show **stderr char count** (e.g. `2303 warn`) instead of warning count (`9`); 20 `.cpp` omit `#include <string>`; `ch30` uses `fflush(stdin)` UB; `ch50` lacks size validation; `ch31`/`ch49` re-seed `srand(time(0))` inside helpers; minor wording issues in `ch01`, `ch58`, `ch59`, `ch60` |
| **Python DSA (`dsa-python/`)** | 17 total (12 `.py`, 2 `.md`, 3 `.html`) | 17/17 match `main`, **0 missing/extra** | N/A (interpreted) | **12/12** `.py` exit `rc=0`, `stderr=0` (repo bugs caught/demonstrated inside drivers; `put()` full-table infinite loop independently confirmed via 2s timeout) | 13 stale `c:\Users\Nidhi\Downloads\python\...` path refs across 3 files; outdated "Transcript ends here / Not available" notices left in `notes_video2.md` above its own Supplement; Video 1 `height <= log2(N) + 1` inaccuracy; Video 2 `O(N)` stack space wording nuance; all deliberate CampusX repo bugs verified |

---

## Part 1: C++ Preservation & Real Verification (`cpp/`)

### 1.1 Preservation Manifest & Git Comparison

- Compared all `cpp/` non-HTML files against `git main`:
  - `main` non-HTML count: **72** (`cpp/notes.md` + 70 `.cpp` + 1 `.sh`)
  - Disk non-HTML count: **72**
  - Only in `main`: `[]` | Only on disk: `[]`
  - Byte-identical: **71**
  - CRLF-only diff: **1** (`cpp/notes.md`)
  - Content diffs: **0**
- Branch note (`main` vs `redesign/claude-academy` across `cpp/` and `dsa-python/`):
  - Only the 4 HTML files differ (`cpp/notes.html`, `dsa-python/index.html`, `dsa-python/dsa_video1.html`, `dsa-python/dsa_video2.html`), each with a 3-line header/favicon diff (`favicon.svg` link removed and `Live Claude Hub` renamed to `Live Hub` on the redesign branch). Zero differences on `.md`, `.cpp`, `.py`, or `.sh` files.

### 1.2 Structural Counts Verification

| Item | Expected | Verified Actual | Evidence |
| :--- | :--- | :--- | :--- |
| Modules | 9 | **9** | `notes.md` (`## M1:` to `## M9:`), `notes.html` (9 module sections) |
| Chapters | 60 | **60** | `notes.md` (`### 01.` to `### 60.`), `notes.html` (60 unique `id="ch-N"` cards) |
| Source files in `cpp/code/` | 71 | **71** | **70** `.cpp` + **1** `.sh` (`ch01_windows_compiler_setup.sh`); 71/71 listed in `notes.md` cheat sheet (54 `passed`, 16 `compiled_not_run`, 1 `not_runnable`) |
| Inline SVG diagrams | 26 | **26** | `notes.html` has 26 `<svg>` tags (all 26 carry `viewBox`; 5 use `width="100%"`, 21 use responsive viewBox sizing; 17 carry `aria-label`). Note: 36 `<figure>` elements exist total (10 non-SVG wrappers). |
| Glossary terms | 74 | **74** | `notes.html` `<section id="glossary">` contains 74 `<dt>` entries; header reads `Glossary (74 terms)` |
| Self-test questions | 10 | **10** | `notes.html` `<section id="selftest">` contains 10 `class="quiz-item"` entries |
| Em-dashes (`\u2014`) | 0 | **0** | `cpp/notes.md`: 0, `cpp/notes.html`: 0 |

### 1.3 Four-Tier Verification Matrix (Strictly Separated)

| Verification Layer | Scope | Result | Details |
| :--- | :--- | :--- | :--- |
| **1. Compilation Success** | All 70 `.cpp` files | **70/70 pass (0 errors)** | Tested with `g++ -std=c++17 -Wall -Wextra -fsyntax-only` (GCC 16.1.0, MSYS2 `ucrt64`, 11.1s parallel). **63 clean pass**, **7 pass with warnings** (20 individual warning diagnostics total). |
| **2. Runtime Correctness** | 70 `.cpp` + 1 `.sh` | **48/48 non-interactive `.cpp` link+run `rc=0`**; **22 interactive not run with stdin**; **1 `.sh` not runnable as C++** | All 48 non-interactive files compiled, linked to temp `.exe`, executed, returned `rc=0`, and temp dirs were deleted. Note: `cpp/notes.md` cheat sheet marks **54** `passed` (those 48 + 6 interactive programs given scripted stdin in an earlier build: `ch10`, `ch13`, `ch16`, `ch40`, `ch46`, `ch50_dynamic_memory`), **16** `compiled_not_run` (`ch08`, `ch11`, `ch12_switch_grade`, `ch12_switch_month`, `ch15`, `ch17`, `ch18`, `ch19`, `ch22_rectangle`, `ch25`, `ch30`, `ch31`, `ch37_search_int`, `ch37_search_string`, `ch42`, `ch49`), and **1** `not_runnable` (`ch01_windows_compiler_setup.sh`). |
| **3. Conceptual Correctness** | `notes.md`, `notes.html`, all 70 `.cpp` | **Issues found (see 1.4 & 1.5)** | Multi-character literal inaccuracy (high priority), HTML warning-count badge bug (high priority), unvalidated `new char[size]`, `fflush(stdin)` UB (flagged in AI note), `srand(time(0))` wording/placement, minor wording inaccuracies in `ch01`, `ch58`, `ch59`, `ch60`. |
| **4. Manual Review** | Pedagogical clarity, portability, standards accuracy | **Complete with action items** | 20 `.cpp` files rely on transitive `<string>` include from `<iostream>`; `ch01_windows_compiler_setup.sh` uses `mingw64` while current MSYS2 default on this machine is `ucrt64` (already noted at `notes.md` L4194). |

#### Exact `-Wall -Wextra` Compiler Warnings (7 Files, 20 Diagnostics Total)

| File | Real Warning Count | Diagnostic Type(s) | Current `notes.html` Badge (Bug!) | Root Cause of Badge Bug |
| :--- | :--- | :--- | :--- | :--- |
| `ch02_variables_types.cpp` | **9** | `-Wunused-variable` (`year`, `days`, `gpa`, `temperature`, `grade`, `initial`, `student`, `power`, `forSale`) | `Verified: ran (2303 warn)` | Badge prints `len(stderr)` char count (1813 chars on GCC 16.1.0), not warning count |
| `ch03_const_circumference.cpp` | **3** | `-Wunused-variable` (`LIGHT_SPEED`, `WIDTH`, `HEIGHT`) | `Verified: ran (931 warn)` | Same `len(stderr)` bug (735 chars on GCC 16.1.0) |
| `ch09_math_functions.cpp` | **2** | `-Wunused-variable` (`x`, `y`) | `Verified: ran (599 warn)` | Same `len(stderr)` bug (452 chars on GCC 16.1.0) |
| `ch29_scope.cpp` | **2** | `-Wunused-variable` (two `myNum` locals) | `Verified: ran (725 warn)` | Same `len(stderr)` bug (529 chars on GCC 16.1.0) |
| `ch34_iterate_array.cpp` | **2** | `-Wsign-compare` (`int` vs `size_t` from `sizeof`) | `Verified: ran (924 warn)` | Same `len(stderr)` bug (777 chars on GCC 16.1.0) |
| `ch42_quiz_game.cpp` | **1** | `-Wsign-compare` (`int` vs `size_t` from `sizeof`) | `Compiled (553 warn)` | Same `len(stderr)` bug (455 chars on GCC 16.1.0) |
| `ch49_tic_tac_toe.cpp` | **1** | `-Wunused-parameter` (`computer` in `checkWinner`) | `Compiled (489 warn)` | Same `len(stderr)` bug (391 chars on GCC 16.1.0) |

#### Link+Run Spot-Check Outputs (Sample of 16 Key Non-Interactive Programs)

All 48 non-interactive `.cpp` files compiled, linked, and exited `rc=0`. Representative outputs:
- `ch01_hello_world.cpp`: `I like pizza! | It's really good!`
- `ch06_arithmetic_operators.cpp`: `students: 20 | remainder: 2 | resultA: 7 | resultB: -7`
- `ch07_type_conversion.cpp`: `3 | d | 80%`
- `ch23_random_dice.cpp`: `2 | 3 | 2`
- `ch33_sizeof.cpp`: `8 bytes | 32 bytes | 1 bytes | 1 bytes | 5 bytes | 5 elements | 4 elements`
- `ch36_pass_array.cpp`: `$150.03`
- `ch38_bubble_sort.cpp`: `1 2 3 4 5 6 7 8 9 10`
- `ch44_pass_by_value_vs_ref.cpp`: `X: water | Y: Kool-Aid`
- `ch48_null_pointers.cpp`: `address was assigned! | 123`
- `ch50_dynamic_int.cpp`: `address: 0x1ce460bd320 | value: 21`
- `ch52_function_templates.cpp`: `2 | 2.1 | 2 | 2.1`
- `ch54_pass_structs.cpp`: `0x... | Mustang | 2023 | silver | 0x... | Corvette | 2024 | gold`
- `ch55_enums.cpp`: `It is Sunday!`
- `ch58_constructor_overloading.cpp`: `pepperoni | mushrooms | peppers`
- `ch59_getters_setters.cpp`: `The temperature setting is: 5`
- `ch60_inheritance_shapes.cpp`: `Area: 600cm | Volume: 1000cm | Area: 314.159cm | Volume: 523.598cm`

### 1.4 Specific Audit of Multi-Character Literals (CRITICAL FINDING)

Exact inaccurate occurrences found in both `cpp/notes.md` and `cpp/notes.html`:

1. **`cpp/notes.md:173`** and **`cpp/notes.html:1068`**:
   > ``char` stores a single character inside single quotes (`'A'`, `'$'`). Storing multiple characters triggers a warning and keeps only the last character.`
2. **`cpp/notes.md:244`** and **`cpp/notes.html:1113`**:
   > `Putting multiple characters in a char (e.g. 'BC') causes a conversion overflow warning and outputs only the last character.`

**Why this is inaccurate / non-portable:**
- In standard C++ (`[lex.ccon]`), a multi-character literal like `'BC'` is **not** a `char` that "keeps only the last character." It is a **conditionally-supported** literal of type `int` with an **implementation-defined** value.
- On GCC 16.1.0 (verified empirically in this audit):
  - Code tested: `char c = 'BC';` alongside `sizeof('BC')`, `std::is_same_v<decltype('BC'), int>`, and `'BC'`
  - Compiler warnings emitted:
    - `warning: multi-character character constant [-Wmultichar]`
    - `warning: overflow in conversion from 'int' to 'char' changes value from '16963' to '67' [-Woverflow]`
  - Runtime output: `val=C sizeof=4 is_int=1 int_val=16963` (`16963 = ('B' << 8) | 'C' = 66*256 + 67`)
- Assigning `'BC'` to a `char` performs a **narrowing conversion** from that implementation-defined `int` (`16963`) to `char` (truncating to low byte `67` = `'C'` on GCC/x86-64). Other compilers or byte orders can yield different `int` values, and printing `std::cout << 'BC'` directly prints `16963`, NOT `'C'`.
- **Recommended fix:** State clearly that `'BC'` is a multi-character literal of type `int` with an implementation-defined value (`-Wmultichar`), and narrowing it to `char` (`-Woverflow`) only happens to yield `'C'` on GCC/MSVC because they pack bytes left-to-right; never rely on it in portable C++.

### 1.5 Audit of All Requested C++ Concept Areas

| Topic | File & Line(s) | Status | Exact Finding / Recommendation |
| :--- | :--- | :--- | :--- |
| **Multi-character literals** | `notes.md:173, 244`; `notes.html:1068, 1113` | **INACCURATE** | Claims storing multiple characters "keeps only the last character". Actually type `int` with implementation-defined value (`[lex.ccon]`), narrowed to `char`. See Section 1.4. |
| **HTML warning badges** | `notes.html` (7 code cards, e.g. L1113 area) | **BUG** | Displays stderr char lengths (`2303`, `931`, `599`, `725`, `924`, `553`, `489 warn`) instead of actual warning counts (`9`, `3`, `2`, `2`, `2`, `1`, `1`). |
| **Undefined behavior & uninitialized variables** | `notes.md:1199, 1529, 1879, 2502, 2909, 2943, 4095, 4197, 4198` | **MOSTLY ACCURATE (1 unfixed demo)** | Good AI corrections on uninitialized local `int` (`ch19`/`ch25`), out-of-bounds loop (`ch40`), null pointer deref (`ch48`). **However**, `ch30_banking.cpp:24` still executes `fflush(stdin)` (UB in standard C++), even though `notes.md:1879` warns about it. Recommend clearly marking it as UB inside the code comment (already noted) or offering the portable `cin.ignore` variant alongside. |
| **`rand()` / `srand()`** | `notes.md:1372-1473, 3091, 4202`; `ch31:44`; `ch49:75` | **MISLEADING WORDING + RE-SEED BUG** | 1) `notes.md:3091` says: `"call srand(time(0)) once in main() if you want different sequences across fast consecutive calls"`. **Inaccurate:** `time(0)` has 1-second resolution; seeding once prevents *repeating* the same value inside the same run, NOT giving different sequences across separate runs within the same second. 2) `ch31_rock_paper_scissors.cpp:44` (`getComputerChoice`) and `ch49_tic_tac_toe.cpp:75` (`computerMove`) both call `srand(time(0))` inside helper functions instead of once in `main()`. 3) Modulo bias (`rand() % 6`) and modern `<random>` (`std::mt19937` + `std::uniform_int_distribution`) are never mentioned. |
| **Raw `new` / `delete` & memory leaks** | `notes.md:3093-3169`; `ch50_dynamic_int.cpp`; `ch50_dynamic_memory.cpp:8-10` | **INCOMPLETE / UNSAFE** | Both code files properly pair `new`/`delete` and `new[]`/`delete[]`. **However**, `ch50_dynamic_memory.cpp:8-10` passes unvalidated user `int size` directly into `new char[size]` (negative input causes `std::bad_array_new_length` crash; non-numeric input leaves `size` uninitialized in C++<11 or `0` in C++11+ and may fail stream). Neither notes nor AI box mentions `std::vector` or `std::unique_ptr` (RAII) or exception safety. |
| **`sizeof` & array decay** | `notes.md:2065-2230`; `ch33`, `ch34`, `ch36` | **ACCURATE (minor nuance)** | Correctly notes array-to-pointer decay in Ch 36 and correctly corrects narration about `std::string` being a class object (not a Java-style reference) at `notes.md:2111`. Minor note: `ch34:7,13` and `ch42:30` trigger `-Wsign-compare` because `int i` is compared against `size_t` returned by `sizeof`; modern C++17 offers `std::size(arr)`. |
| **`std::cin` / `getline`** | `notes.md:521-575, 1084, 1879` | **ACCURATE (minor caveat)** | Accurately explains leftover `'\n'` and `std::getline(std::cin >> std::ws, name)`. Caveat worth adding: `std::ws` also consumes *intentional* leading spaces/blank lines, whereas `cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n')` discards only up to the newline. Also `ch17_string_methods.cpp` (`notes.md:1084`) does not guard empty/failed reads. |
| **Integer division** | `notes.md:171, 238, 407, 470, 482, 517, 2564, 3838, 3939` | **ACCURATE** | Consistently and accurately explains `int / int` truncation (`20/3 = 6`, `8/10 = 0`, `4/3 = 1` vs `4/3.0`). Minor note in Ch 13 (`ch13_calculator.cpp:34`): `num1 / num2` has no `num2 == 0` guard (AI note at `notes.md:893` flags this properly). |
| **`switch` fallthrough** | `notes.md:725, 1428, 1431, 4090` | **ACCURATE (late placement)** | Fallthrough is clearly defined in Ch 24 (`notes.md:1428, 1431`) and the Glossary (`notes.md:4090`), **but omitted from Ch 12 (`Switches`, `notes.md:719-829`)**, where students first learn `switch` and `break`. Also `[[fallthrough]];` (C++17) is not mentioned. |
| **Pass by value vs reference** | `notes.md:2674-2770, 3369-3375` | **MOSTLY ACCURATE (slight conflation)** | `notes.md:2688` says `"parameters refer to the original variables' memory addresses"` (slightly conflates reference alias semantics with pointers; references are aliases that cannot be null or reseated). Ch 45/54 correctly explain `const T&` avoids copies and prevents mutation. Note: `ch46_luhn_validator.cpp` passes `const std::string cardNumber` by value instead of `const std::string&`. |
| **`using namespace std;`** | `notes.md:298-300, 332-351, 3284` | **ACCURATE** | Properly warns against `using namespace std;` and uses explicit `std::` across **all 70 `.cpp` files** (0 files use `using namespace std;`). Good consistency! |
| **Missing `#include <string>`** | 20 `.cpp` files (see list below) | **NON-PORTABLE** | `notes.md:248` explicitly advises `#include <string>` for portability, yet 20 `.cpp` files use `std::string` without `#include <string>` (relying on transitive inclusion from `<iostream>`): `ch02`, `ch04_using_specific`, `ch05`, `ch08`, `ch17`, `ch18`, `ch41`, `ch42`, `ch43`, `ch44`, `ch45`, `ch46`, `ch47`, `ch53`, `ch54`, `ch56_oop_car`, `ch56_oop_human`, `ch57_constructors_car`, `ch57_constructors_student`, `ch58`. |
| **Ch 01 `return 1` wording** | `notes.md:159` | **MINOR INACCURACY** | States `"returning 1 means an issue occurred"`. More accurately, returning `0` (or `EXIT_SUCCESS`) indicates success, and *any non-zero value* (conventionally `1` or `EXIT_FAILURE`, not only `1`) indicates failure. |
| **Ch 58 Most Vexing Parse** | `notes.md:3758` | **MINOR INACCURACY** | States `"Write Pizza pizza3; without parentheses, otherwise the compiler warns/treats it differently."` In C++, `Pizza pizza3();` is not merely a warning: it declares a **function** named `pizza3` taking no arguments and returning `Pizza` (the "most vexing parse"). |
| **Ch 59 non-`const` getter** | `notes.md:3795`; `ch59_getters_setters.cpp` | **MINOR OMISSION** | `int getTemperature()` is not marked `const`, so it cannot be called on a `const Stove&`. |
| **Ch 60 `Shape` inheritance** | `notes.md:3895-3934`; `ch60_inheritance_shapes.cpp` | **MINOR OMISSIONS** | `Shape::area` and `Shape::volume` are uninitialized in `Shape` (if someone constructs `Shape` directly), `Shape` has no `virtual` destructor (unsafe for polymorphic `delete`), and prints `"cm"` instead of `"cm^2"` / `"cm^3"` (already noted at `notes.md:4204`). |
| **Ch 01 MSYS2 path** | `ch01_windows_compiler_setup.sh:7` | **OUTDATED PATH** | Script instructs adding `C:\msys64\mingw64\bin`, whereas current MSYS2 default (and this machine's GCC 16.1.0) uses `C:\msys64\ucrt64\bin` (already flagged at `notes.md:4194`). |

### 1.6 Original Bro Code Course Material vs Study Hub Additions

| Category | Origin | Location & Scope |
| :--- | :--- | :--- |
| **60 chapters, timestamps, concepts, code reconstructions** | Original Bro Code 6-hour video (`-TkoO8Z07hI`), reconstructed from narration (`[verify]` flagged) | `cpp/notes.md` (Ch 01-60), `cpp/code/*.cpp` (70 files) + `ch01_windows_compiler_setup.sh` |
| **Explicit AI notes / narration corrections / bug fixes** | Study Hub AI additions (explicitly labeled `"Added by AI, not from the video"` / `"Correction to narration"` / `"Bug fix over video narration"`) | **18** `callout-ai` blocks in `cpp/notes.html`; **31** labeled AI/correction/review lines in `cpp/notes.md` (Ch 02 `<string>`, Ch 05 `_t` POSIX note, Ch 09 `<algorithm>`, Ch 13 div-by-zero, Ch 17 `erase(pos, count)`, Ch 19/25 uninitialized `int`, Ch 23/24 `<cstdlib>`/`RAND_MAX`, Ch 30 `fflush(stdin)` UB, Ch 31 case/return, Ch 33 `std::string` sizeof correction, Ch 35 C++11 name, Ch 39 `<algorithm>`, Ch 40 bounds guard, Ch 45 `const T*` vs `T* const`, Ch 49 precedence fix, plus 12 Review Notes at L4194-4205) |
| **26 Inline SVG Diagrams** | Study Hub additions | `cpp/notes.html` (all 26 `<svg>` blocks with `viewBox`) |
| **74-Term Glossary** | Study Hub additions | `cpp/notes.html` (`id="glossary"`), `cpp/notes.md` (`L4022-4096`) |
| **10 Self-Test Q&A** | Study Hub additions | `cpp/notes.html` (`id="selftest"`), `cpp/notes.md` (`L4098-4118`) |
| **Code Cheat Sheet & Verification Metadata** | Study Hub additions | `cpp/notes.md` (`L3946-4020`, `L4120-4205`), `cpp/notes.html` (badges, search, progress checkboxes, offline syntax highlighter, dark mode toggle) |

---

## Part 2: Python DSA Preservation & Real Verification (`dsa-python/`)

### 2.1 Preservation Manifest & Counts

- Git comparison against `main`: **17/17 files present**, **0 missing**, **0 extra**.
- File inventory:
  - **HTML (3):** `index.html` (1558 lines), `dsa_video1.html` (2276 lines, 7 SVGs, 8 sections), `dsa_video2.html` (4833 lines, 15 SVGs, 12 sections)
  - **Markdown (2):** `notes_video1.md` (545 lines), `notes_video2.md` (2651 lines)
  - **Python Video 1 (4):** `01_user_database_brute.py` (87L), `02_binary_tree.py` (144L), `03_bst_and_treemap.py` (222L), `04_hash_tables.py` (134L)
  - **Python Video 2 (8):** `01_dynamic_array_meralist.py` (137L), `02_linked_list.py` (379L), `03_stack_linked_list.py` (211L), `04_stack_array.py` (63L), `05_queue_linked_list.py` (136L), `06_hashing_linear_probing.py` (107L), `07_hashing_chaining.py` (246L), `08_searching_sorting.py` (214L)
- **`index.html` Roadmap & Patterns:**
  - **29 roadmap topics** verified: `v2` only = **12**, `v1` only = **4**, `both` = **3**, `none` (not covered in either scoped video) = **14** (12+4+3+14 = 29).
  - **24 LeetCode pattern cards** verified (`class="pat-card"` = 24), explicitly badged `"Added by AI, not from the videos"`.
  - Em-dashes (`\u2014`): 0 across verified text files.

### 2.2 Source Provenance: Reconstructed vs Official Repo

| Video / Track | Source Provenance | Verification Status |
| :--- | :--- | :--- |
| **Video 1 (freeCodeCamp / Jovian, Aakash N S, `pkYVOmU3MgA`)** | **ALL 4 `.py` files reconstructed from spoken narration** because linked Jovian notebooks returned **HTTP 502**. Scoped to Lesson 2 (`02:33:29 - 04:30:33`) and Assignment 2 (`04:30:33 - 05:16:47`). Linked Lists are **not** in the video recording (clearly noted). | Clearly labeled `[reconstructed from narration - verify]` in file docstrings, `notes_video1.md`, `dsa_video1.html`, and `index.html`. |
| **Video 2 (CampusX, Nitish Singh, `f9Aje_cN_CY`)** | **8 `.py` files extracted from official CampusX GitHub repo** (`github.com/campusx-official/dsa-using-python`: `dynamic_arrays.md`, `Linked_List.md`, `stacks_using_linkedlists.md`, `stacks_using_arrays.md`, `queue_LL_implemetation.md`, `hashing_linear_probing.ipynb`, `hashing_via_chaining.ipynb`, `searching_sorting.md`), cross-checked with video transcript. | Deliberate repo bugs preserved or demonstrated in test drivers; 2 fixes applied directly in runnable scripts where repo code cannot execute (`04_stack_array.py` `self.stack`, `08_searching_sorting.py` working `merge_sort` alongside `merge_sort_repo_buggy`). |

### 2.3 Real Execution Results (ALL 12 `.py` Files, Python 3.13.18)

| File | Provenance | Exit Code | Stderr | Observed Output / Bug Demos |
| :--- | :--- | :--- | :--- | :--- |
| `video1/01_user_database_brute.py` | Reconstructed (502) | `0` | 0 | `Listed usernames: ['aakash', 'biraj', 'hemanth', 'siddhant']` / `ALL CHECKS PASSED` |
| `video1/02_binary_tree.py` | Reconstructed (502) | `0` | 0 | `In-order traversal: [1, 3, 2, 3, 4, 5, 6, 7, 8]`, `Height: 4 Size: 9` / `ALL CHECKS PASSED` |
| `video1/03_bst_and_treemap.py` | Reconstructed (502) | `0` | 0 | `TreeMap keys in order: ['aakash', ... 'vishal']` / `ALL CHECKS PASSED` |
| `video1/04_hash_tables.py` | Reconstructed (502) | `0` | 0 | `04_hash_tables.py: ALL CHECKS PASSED` |
| `video2/01_dynamic_array_meralist.py` | Official repo | `0` | 0 | Runs full `MeraList` driver; confirms `L[10]` returns string `'IndexError'`, `find(999)` returns `'ValueError - not in list'`, `pop()` prints `4.5` (returns `None`), `pop()` on empty returns `'Empty List'`, `__str__` omits quotes around strings |
| `video2/02_linked_list.py` | Official repo | `0` | 0 | Confirms `replace_max` empty-list `AttributeError`, `change_sentence` stale `len(P4) == 16` (actual nodes: `15`), `mcq_fun` prints `1 2 3 4 4 3 2 1` |
| `video2/03_stack_linked_list.py` | Official repo | `0` | 0 | Confirms `reverse_string` (`aidlaH`), `check_balanced_parenthesis` (`{[(a+b)] -> False`), `celebrity` (`No celebrity`, `Celebrity is 2`) |
| `video2/04_stack_array.py` | Official repo (fixed `self.__stack` -> `self.stack` to run) | `0` | 0 | Confirms `push(7)` returns `'Overflow'`, `pop()` prints instead of returning, stale backing list `[4, 5, 6]` remains with `top = -1` |
| `video2/05_queue_linked_list.py` | Official repo | `0` | 0 | Confirms dangling `q.rear.data: 8` when `is_empty()` is `True`, and `dequeue_stack() return value: None` |
| `video2/06_hashing_linear_probing.py` | Official repo | `0` | 0 | Confirms `'None wala Not Found'`, `TypeError: unhashable type: 'list'`, deterministic collision trace `[51, 36, 41, 22, 37]`. **Independent 2s timeout proof confirmed `Dictionary(2).put('c', 3)` hangs in an infinite loop on a full table.** |
| `video2/07_hashing_chaining.py` | Official repo | `0` | 0 | Confirms `Bug 1 - len(D2) after deleting 'ruby1' (still 4, not 3): 4` and `Bug 2 - Caught AttributeError on del from empty bucket: 'NoneType' object has no attribute 'key'` |
| `video2/08_searching_sorting.py` | Official repo + fixed `merge_sort` | `0` | 0 | Confirms `merge_sort_repo_buggy([2, 5, 1, 6, 4, 7, 9, 0]) -> None` and `merge_sort_repo_buggy([5]) -> RecursionError` |

### 2.4 Python DSA Bugs, Edge Cases & Conceptual Findings

#### Deliberate / Original Repo Bugs (Properly Preserved or Flagged)

| File / Class | Bug | Severity | Recommended Action |
| :--- | :--- | :--- | :--- |
| `01_dynamic_array_meralist.py` (`MeraList`) | `insert()` lacks bounds validation (`pos < 0` or `pos > n`); `pop()` prints instead of returning; `clear()` omits `self.A = self.__make_array(1)`; `__getitem__` returns `'IndexError'` string; `__delitem__` silent on bad index; `__str__` omits quotes | Medium (pedagogical) | Already documented; add concise side-by-side "Pythonic Fix" snippet if desired |
| `02_linked_list.py` (`LinkedList`) | `__getitem__` returns string `'IndexError'` instead of `raise IndexError` (causes infinite loop in `for x in L:`); `replace_max` crashes on empty list; `change_sentence` crashes if `*`/`/` at tail and forgets `self.n -= 1` | High (runtime crash / infinite loop) | Already flagged; keep buggy repo version clearly marked and provide safe fix block |
| `03_stack_linked_list.py` | `text_editor` pushes `"Stack Empty"` on underflow and treats any non-`'u'` char as `'r'`; `celebrity(L)` calls `O(n)` `s.size()` inside loop (`O(n^2)` total) and crashes on empty matrix `L = []` | Medium-High | Add `self.count` cache fix note + empty-input guard (`if not L: return`) |
| `04_stack_array.py` | Original repo `self.__stack` vs `self.stack` raises `AttributeError` (fixed in runnable `.py`); `pop()` prints and returns `None`; missing `peek()` | Medium | Clearly show original vs fixed diff in HTML/MD |
| `05_queue_linked_list.py` | `Queue.dequeue()` leaves dangling `self.rear` when emptied and returns `None`; `dequeue_stack()` omits `return` before `b.pop()`; `a`, `b` are global stacks | Medium | Keep flagged; add clean `QueueUsingStacks` class reference |
| `06_hashing_linear_probing.py` | `put()` has no `new_hash_value == hash_value` guard -> **confirmed infinite loop on full table**; no deletion/tombstones; `__str__` prints and returns `""` | High (hang) | Keep warning prominent; show 2-line full-table guard fix |
| `07_hashing_chaining.py` | `LL.remove()` evaluates `self.head.key == key` before `self.head == None` (`AttributeError` on empty bucket); `Dictionary.__delitem__` forgets `self.size -= 1`; `rehash()` prints load factors via `self.put()` | High (crash / stale `len`) | Keep flagged; show 2-line order-swap + `self.size -= 1` fix |
| `08_searching_sorting.py` | `merge_sort_repo_buggy` missing `len(arr) <= 1` base case (`RecursionError`) and drops recursive return values (`None`); `merge_arrays` uses `<` instead of `<=` (breaks stability on ties); `is_sorted` shadows built-in `sorted`; `selection_sort` shadows built-in `min` | High (crash / wrong stability) | Already clearly separated; consider renaming `sorted`/`min` locals in clean variant |
| `video1/04_hash_tables.py` | `get_valid_index` uses `while True:` with no full-table check (hangs if table is 100% full and key absent) | Medium | Already documented in `notes_video1.md:445` |

#### Conceptual / Big-O / Wording Issues Found in DSA Notes

1. **`notes_video1.md:31, 491, 514` and `dsa_video1.html:2042`**:
   - States `"height <= log2(N) + 1"` / `"log2(N + 1) in a balanced tree"`.
   - **Technically inaccurate:** For a binary tree of node-count height `h`, `N <= 2^h - 1` implies `h >= log2(N + 1)` (minimum height is `ceil(log2(N + 1))`). A height-balanced (AVL) tree can actually have height up to `~1.44 * log2(N + 2)`. Only a *complete* (perfectly packed) tree has `h = floor(log2(N)) + 1`.
2. **`notes_video2.md:2650`** (Merge Sort auxiliary space):
   - States `"to reduce ~2N auxiliary list space to O(N) stack space"`.
   - **Inaccurate term:** Merge Sort's recursion call stack is **`O(log N)`** depth, NOT `O(N)`. Slicing `arr[:mid]` / `arr[mid:]` uses `O(N)` temporary slice memory (heap allocation), not stack space.
3. **`notes_video2.md:2227`** (Monkey Sort / Bogo Sort):
   - Marks `Adaptive?` as `"Yes (0 shuffles if sorted)"`. Note: usually Bogo Sort is treated as trivially O(N) best-case rather than a meaningful adaptive algorithm (minor).
4. **`notes_video1.md:540-545`** & `03_bst_and_treemap.py:151`:
   - `TreeMap.__setitem__` calls `balance_bst(self.root)` on every new insert (`O(N)` per insert, which is accurately noted in the complexity table at `notes_video1.md:82`).
5. **LeetCode pattern cards (`dsa-python/index.html`)**:
   - All 24 cards reviewed at summary level: spot-it clues, steps, and related cross-links are accurate and clearly badged `"Added by AI, not from the videos"`. Note: `pat-array` formula `pref[i] = pref[i-1] + nums[i-1]` assumes 1-indexed `pref` of size `n+1` with `pref[0] = 0` (worth stating explicitly so beginners do not hit `IndexError` or wrong wrap-around).

### 2.5 Duplicated, Outdated & Stale Info Across `dsa-python/`

| Issue | Locations (Exact Count & Lines) | Details & Fix |
| :--- | :--- | :--- |
| **Stale local `file:///` & Windows paths** (`c:\Users\Nidhi\Downloads\python\...`) | **13 occurrences total**: `notes_video1.md:7-10` (4), `notes_video2.md:14, 403, 461, 1033-1035, 1730-1731` (8), `dsa_video2.html:1334` (1) | Point to the pre-migration `Downloads\python` folder instead of relative `code/video1/...` and `code/video2/...` inside `study-hub/dsa-python/`. |
| **Outdated / contradictory transcript-gap notice** | `notes_video2.md:1052, 1054, 1668-1670, 1702` vs `notes_video2.md:1714-1721` | Lines 1052, 1054, 1668-1670, and 1702 still claim `"Transcript Ends Here"` / `"Recursion MCQs: Not available in the provided files"`, even though the **Supplement at L1714-1721** already recovered `06:25:53 - 06:46:14` (and `dsa_video2.html:2321, 4635` reflects the recovered supplement). Consolidate and update the stale notices. |
| **Out-of-date cross-ref text in `index.html` vs `notes_video2.md`** | `index.html` roadmap item `16` (Quick Sort) | Correctly notes Cells 29-33 exist in Video 2 repo outside timestamps; consistent with `notes_video2.md:2651`. No mismatch there. |
| **Video 1 HTTP 502 / reconstructed warnings** | `index.html:1275`, `dsa_video1.html` (15 hits), `notes_video1.md` (11 hits) | Consistently synchronized across all 3 files; keep as-is until/unless original Jovian notebooks come back online. |
| **Duplicate content across `.md` and `.html`** | `notes_video1.md` <-> `dsa_video1.html`; `notes_video2.md` <-> `dsa_video2.html` | Expected offline-bundle mirroring (MD is source/reference, HTML is styled study site). However, edits must stay synchronized (for example, fixing the stale `Downloads\python` path in both `notes_video2.md:403` and `dsa_video2.html:1334`, and fixing `height <= log2(N)+1` in both `notes_video1.md:491` and `dsa_video1.html:2042`). |
| **Redundant `Live Hub` external link** | `index.html:1186`, `dsa_video1.html:919`, `dsa_video2.html:919` | Points to external `claude.ai/artifact/...` URL; verify whether this should remain when redesigning offline-first Study Hub. |

---

## Summary of Priority Fixes (For Implementation Phase)

1. **[P0 - C++ Accuracy]** Fix multi-character literal explanation in `cpp/notes.md:173, 244` and `cpp/notes.html:1068, 1113` (state type `int`, implementation-defined value, `-Wmultichar` / `-Woverflow`, narrowing conversion).
2. **[P0 - C++ HTML Bug]** Fix `Verified: ran (2303 warn)` style badges in `cpp/notes.html` for `ch02`, `ch03`, `ch09`, `ch29`, `ch34`, `ch42`, `ch49` so they display actual warning counts (`9, 3, 2, 2, 2, 1, 1`) instead of `len(stderr)` character lengths.
3. **[P1 - DSA Stale Links]** Replace all **13** stale `c:\Users\Nidhi\Downloads\python\...` paths with relative `code/video1/...` and `code/video2/...` links across `notes_video1.md`, `notes_video2.md`, and `dsa_video2.html`.
4. **[P1 - DSA Contradiction]** Remove/update the stale `"Transcript Ends Here / Not available"` notices in `notes_video2.md:1052, 1054, 1668-1670, 1702` now that the `06:25:53 - 06:46:14` supplement exists at L1714-1721.
5. **[P1 - C++ Portability & Safety]** Add `#include <string>` to the 20 `.cpp` files omitting it; add `size > 0` validation note/guard to `ch50_dynamic_memory.cpp` and mention `std::vector`/`std::unique_ptr`; move `srand(time(0))` out of helpers in `ch31`/`ch49` notes and correct the `"fast consecutive calls"` wording at `notes.md:3091`.
6. **[P2 - C++ & DSA Minor Precision]** Update `ch01` `return 1` wording, Ch 12 switch fallthrough mention (+ C++17 `[[fallthrough]]`), Ch 58 Most Vexing Parse wording, Ch 59 `const` getter note, Ch 60 `virtual` destructor/uninitialized members note, `notes_video1.md` / `dsa_video1.html` balanced-tree height inequality (`>= log2(N+1)` min vs `~1.44 log2(N)` AVL max), `notes_video2.md:2650` `O(log N)` stack vs `O(N)` slice space, and `pat-array` `pref[0] = 0` initialization note.
