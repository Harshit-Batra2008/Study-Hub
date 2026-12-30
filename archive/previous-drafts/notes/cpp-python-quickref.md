# C++ vs Python Quick Reference (Programming Languages - P0)

> Status: Hosted on Study Hub. Complements the existing full **Bro Code C++ Notes** (`cpp/notes.html`) and **Python DSA Study Sites** (`dsa-python/index.html`).

## Side-by-Side Fundamentals

| Concept | Python | C++ |
| :--- | :--- | :--- |
| Typing | Dynamic, checked at runtime | Static, checked at compile time |
| Dynamic array | `list` (`a.append(x)`, `len(a)`) | `std::vector<int>` (`v.push_back(x)`, `v.size()`) |
| Hash map | `dict` (`d[k] = v`, `k in d`) | `std::unordered_map<K, V>` |
| Sorted map / BST | Not built-in (Video 1 builds `TreeMap`) | `std::map<K, V>` (balanced tree) |
| Hash set | `set` (`s.add(x)`) | `std::unordered_set<T>` |
| Stack / Queue | `list` / `collections.deque` | `std::stack<T>` / `std::queue<T>` |
| References / Pointers | Everything is an object reference | Explicit values, `&` references, `*` pointers |
| Memory cleanup | Garbage collected | Scope-based (RAII) / smart pointers (`unique_ptr`); avoid raw `new`/`delete` leaks |
| Compile / Run | `python file.py` | `g++ -std=c++17 -Wall -Wextra file.cpp -o app && ./app` |

## Common Cross-Language Traps
1. **Integer division**: Python uses `//` (`5 // 2 == 2`, `/` gives `2.5`). C++ uses `/` on ints (`5 / 2 == 2`).
2. **Negative modulo**: Python `-1 % 5 == 4`. C++ `-1 % 5 == -1` (write `((x % m) + m) % m` when wrapping indices!).
3. **Pass by value vs reference**: C++ copies `vector`/`string` by value unless you pass `const auto&`!
4. **Uninitialized variables**: Python raises `NameError`. C++ reads garbage memory (undefined behavior).
5. **Overflow**: Python ints have arbitrary precision. C++ `int` overflows past `~2.14e9` (use `long long` for large sums).

## Direct Links to Full Existing Notes
- Bro Code C++ Notes (60 chapters + 71 files): `../cpp/notes.html`
- Plain C++ Notes: `../cpp/notes.md`
- Python DSA Hub (Roadmap + 24 Patterns): `../dsa-python/index.html`
- LearnCpp: https://www.learncpp.com/
- Official Python Tutorial: https://docs.python.org/3/tutorial/
