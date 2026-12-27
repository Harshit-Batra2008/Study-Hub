# Video 2 Study Notes: Complete DSA Using Python (CampusX)

---

Source video: https://youtu.be/f9Aje_cN_CY
Official repo: https://github.com/campusx-official/dsa-using-python

---

# Video 2 (Part 1): Algorithmic Complexity & Dynamic Arrays

- **Source**: CampusX DSA using Python by Nitish Singh (Video ID: `f9Aje_cN_CY`)
- **Coverage**: `00:00:00` to `02:49:52` (Chapter 1: Complexity, Chapter 2: Arrays & Dynamic Arrays)
- **Code File**: [01_dynamic_array_meralist.py](file:///c:/Users/Nidhi/Downloads/python/code/video2/01_dynamic_array_meralist.py)

---

## Chapter 1: Algorithmic Complexity (`00:00:00` - `01:32:29`)

**Main Idea**: Measure an algorithm's scalability by tracking how its operations grow with large inputs using Big-O order of growth rather than wall-clock seconds.

### Section Timestamps & Titles
- `[00:00:02 | t=2]` Video Introduction: Good Points, Bad Points, and Target Audience
- `[00:04:49 | t=289]` Course Roadmap and Why Algorithmic Complexity Matters
- `[00:07:24 | t=444]` Defining Efficiency: Time vs. Space (Bike Mileage & AC Power Rating Analogy)
- `[00:09:43 | t=583]` Why Time Efficiency Matters: Google PageRank Example (0.65s)
- `[00:13:01 | t=781]` Why Space Efficiency Matters: Asphalt Lite & Facebook CSS (1 KB Savings)
- `[00:21:45 | t=1305]` Overview: Three Ways to Measure Time Efficiency
- `[00:22:38 | t=1358]` Technique 1: Measuring Execution Time (`time` module) and Its Flaws
- `[00:29:48 | t=1788]` Technique 2: Counting Operations (`c2f` and Sum Loop) and Its Flaws
- `[00:34:45 | t=2085]` Best Case, Average Case, and Worst Case
- `[00:36:14 | t=2174]` Technique 3: Order of Growth (5 Core Principles)
- `[00:39:27 | t=2367]` Big-O Notation and Simplification Rules
- `[00:45:52 | t=2752]` Six Complexity Classes (`O(1)` to `O(2^n)`)
- `[00:55:53 | t=3353]` Practice Problems Walkthrough (18 Announced; ~16 Distinct in Captions)

### Definitions Box
> - **Time Efficiency**: How fast an algorithm solves a problem relative to alternatives.
> - **Space Efficiency**: How much memory/storage an algorithm consumes to solve a problem.
> - **Best Case**: Input arrangement where the algorithm takes the fewest steps (e.g., target at index `0`).
> - **Average Case**: Expected steps when the target is somewhere in the middle.
> - **Worst Case**: Input arrangement requiring maximum steps (e.g., target at the end or absent).
> - **Order of Growth**: A hardware-independent mathematical relationship describing how runtime scales as input size `n` becomes very large.
> - **Big-O Notation (`O(...)`)**: Upper-bound representation of order of growth after dropping additive constants, multiplicative constants, and lower-order terms.

### Why Time and Space Matter
- Writing working code is enough for college, not for production software.
- **Time example (Google)**: Searches billions of web pages for a query like "Kolkata", ranks them with PageRank, and returns results in ~0.65 seconds.
- **Space example 1 (Asphalt Lite)**: The 1.5 GB game crashed on 2 GB RAM phones; Gameloft released a 32 MB Lite version (like FB Lite) to reach low-spec devices.
- **Space example 2 (Facebook CSS)**: Reducing a 20 KB CSS file by 1 extra KB across 1.95 billion daily active users saves ~1.95 TB of daily bandwidth (about Rs. 73,000/day on AWS at ~Rs. 10/GB, justifying a higher developer salary).

### Three Approaches to Measuring Time Efficiency

#### 1. Measuring Wall-Clock Time (`time.time()`)
- Record `start = time.time()` before code and `time.time() - start` after.
- Different algorithms produce different timings (good).
- **Flaw 1 (Hardware dependent)**: Same code runs at different speeds on different CPUs/RAM.
- **Flaw 2 (Implementation sensitive)**: Swapping a `for` loop for a `while` loop changes the measured seconds even for the same logic.
- **Flaw 3 (Small inputs & no formula)**: Tiny inputs hide differences, and timing gives no clear mathematical formula relating input `n` to time.

#### 2. Counting Operations
- Count elementary steps (arithmetic, assignments) inside and outside loops.
- Example `c2f(c)` (`9/5 * c + 32`): always 3 operations regardless of input.
- Example sum `1..x`: `total = 0` (1 op) + loop setting `i` and `total += i` (3 ops * `x`) = `1 + 3x`.
- **Advantage**: Machine-independent and yields a math relationship between input and work.
- **Flaw 1**: Changing `for` to `while` or recursion changes the operation count equation.
- **Flaw 2**: Ambiguity over what counts as an operation (e.g., whether `return total` is counted).

#### 3. Order of Growth & Big-O Notation
- Focus on **very large inputs** (`n -> infinity`) to evaluate scalability.
- Express runtime growth as a function of input size, not exact operation counts.
- Put the **tightest upper bound** on growth: always design and analyze for the **worst case**.
- Keep only the **dominant term** (largest factor); drop additive constants, multiplicative constants, and smaller terms.
- Example simplifications from the video:
  - `1 + 5n` -> drop `1`, drop `5` -> `O(n)`
  - `n^2 + 2n + 2` -> `O(n^2)`
  - `n^2 + n + 100000` -> `O(n^2)`
  - `n + log n` -> `O(n)`
  - `n log n + n` -> `O(n log n)`
  - `n^30 + 3^n` -> `O(3^n)`

### Six Complexity Classes (Best to Worst)
- **`O(1)` Constant**: Runtime stays fixed regardless of `n` (e.g., array indexing via `base_address + 4 * index`, arithmetic operations).
- **`O(log n)` Logarithmic**: Multiplying `n` by a factor only adds a constant number of steps (e.g., binary search halving the search space).
- **`O(n)` Linear**: Runtime grows directly proportionally to `n` (e.g., linear search).
- **`O(n log n)` Linearithmic**: Worse than linear, much better than quadratic (e.g., efficient sorting algorithms like Merge Sort).
- **`O(n^2)` Quadratic**: Doubling `n` multiplies runtime by 4 (e.g., nested loops over the same array).
- **`O(2^n)` Exponential**: Adding 1 to `n` multiplies runtime by 2 (e.g., naive recursive Fibonacci, power set generation). Avoid for large inputs.

### Practice Questions Table (from Video)

| Timestamp | Problem / Pattern | Key Reasoning | Big-O Answer |
| :--- | :--- | :--- | :--- |
| `[00:56:14 \| t=3374]` | Two sequential (non-nested) `for` loops over array (sum & product) | `O(n) + O(n) = O(2n)` -> drop constant `2` | `O(n)` (Linear) |
| `[00:57:57 \| t=3477]` | Two nested `for` loops printing all `(i, j)` pairs | `O(n) * O(n)` | `O(n^2)` (Quadratic) |
| `[00:59:02 \| t=3542]` | `intToStr(n)`: loop with `i % 10` and `i //= 10` | Input `10x` bigger adds only 1 loop iteration | `O(log n)` (Logarithmic) |
| `[01:03:19 \| t=3799]` | Outer loop `n/2` times; inner loop doubles (`j *= 2`) | `(n / 2) * log n` -> drop `1/2` | `O(n log n)` |
| `[01:07:07 \| t=4027]` | Binary search guessing game (halving range each guess) | Search space divided by 2 each step | `O(log n)` (Logarithmic) |
| `[01:08:26 \| t=4106]` | Nested loops printing pairs, inner starts at `i + 1` | `n + (n-1) + ... + 1` proportional to `n^2` | `O(n^2)` (Quadratic) |
| `[01:08:59 \| t=4139]` | Nested loops over two distinct arrays `A` and `B` | Outer runs `len(A)`, inner runs `len(B)` | `O(A * B)` (not `O(n^2)`) |
| `[01:10:44 \| t=4244]` | Two nested `n`-loops with a 3rd innermost constant-bound loop | `n * n * C` -> drop constant `C` | `O(n^2)` (Quadratic) |
| `[01:12:14 \| t=4334]` | Recursive `factorial(n)` | `n` recursive function calls total (`n` -> `n-1` -> ... -> `1`) | `O(n)` (Linear) |
| `[01:14:29 \| t=4469]` | Naive recursive `fibonacci(n)` | Branching tree of 2 calls per step; unbalanced (~`1.7^n` noted, `< 2^n`) | `O(2^n)` (Exponential) |
| `[01:18:10 \| t=4690]` | Recursive powers of 2 up to `n` (calls on `n/2`, `n/4`, ...) | Input halved per recursive call | `O(log n)` (Logarithmic) |
| `[01:20:59 \| t=4859]` | `mod(a, b)` using pure arithmetic (no loops, no recursion) | Fixed arithmetic steps executed by CPU | `O(1)` (Constant) |
| `[01:22:38 \| t=4958]` | Digit extraction loop dividing number by `10` (`123 -> 12 -> 1`) | Input divided by 10 each step | `O(log n)` (Logarithmic) |
| `[01:23:13 \| t=4993]` | Recurrence `T(n) = 3 * T(n - 1)` with `T(0) = 1` | Increasing `n` by 1 multiplies work by 3 (`3^n * T(0)`) | `O(3^n)` (Exponential) |
| `[01:27:42 \| t=5262]` | Recurrence `T(n) = 2 * T(n - 1) - 1` (with `T(0) = 1` in demo) | Expands to `2^n - (2^n - 1) = 1` (constant) | `O(1)` (Constant) |
| `[01:29:58 \| t=5398]` | Recursive Power Set generation | `n = 1, 2, 3, 4` produces `1, 2, 4, 8` subsets | `O(2^n)` (Exponential) |

### Common Mistakes Box
> - Designing algorithms around the **best case** instead of the **worst case**.
> - Writing `O(n^2)` for two nested loops over **different** arrays `A` and `B` instead of `O(A * B)`.
> - Keeping constants or lower-order terms (e.g., writing `O(2n)` or `O(n^2 + n)`).
> - Missing `O(1)` when a function has no loops or recursion (pure arithmetic is constant time).
> - Assuming naive recursive Fibonacci visits a full complete tree of `2^n` nodes (Nitish notes the tree is unbalanced, closer to `~1.7^n`; mathematically `1.618^n` [Added by AI, not from the video]).

---

## Chapter 2: Arrays & Dynamic Arrays (`01:32:29` - `02:49:52`)

### Section Timestamps & Titles
- `[01:32:40 | t=5560]` What Are Data Structures & Why Do We Need Them?
- `[01:37:58 | t=5878]` Linear vs. Non-Linear Data Structures
- `[01:38:56 | t=5936]` Static Arrays: Contiguous Memory and Limitations
- `[01:42:44 | t=6164]` Referential Arrays: Storing Heterogeneous Types
- `[01:47:40 | t=6460]` Dynamic Arrays: Doubling Capacity Strategy
- `[01:51:55 | t=6715]` Proving Python `list` Is a Dynamic Array (`sys.getsizeof`)
- `[01:55:19 | t=6919]` Building `MeraList`: `ctypes`, `__init__`, and `__make_array`
- `[02:01:14 | t=7274]` Implementing `__len__`
- `[02:03:21 | t=7401]` Implementing `append` and `__resize`
- `[02:13:10 | t=7990]` Implementing `__str__`
- `[02:17:49 | t=8269]` Implementing `__getitem__`
- `[02:20:15 | t=8415]` Implementing `pop` and `clear`
- `[02:25:24 | t=8724]` Implementing `find`
- `[02:29:05 | t=8945]` Implementing `insert`
- `[02:37:44 | t=9464]` Implementing `__delitem__`
- `[02:44:10 | t=9850]` Implementing `remove`
- `[02:48:57 | t=10137]` Homework: Missing List Features

### 1. Definition & When to Use
A dynamic array is a conceptual linear data structure built on top of fixed-size static arrays that automatically allocates a larger contiguous block and copies existing elements whenever capacity runs out.
Use dynamic arrays when you need `O(1)` random index access and flexible growth without knowing the total item count upfront (like Python's `list`).

### 2. Diagram Specs (Static, Referential, and Dynamic Array Resize)

#### A. Static Array (Homogeneous, Fixed Size)
```text
Memory Addresses:  [100]   [104]   [108]   [112]   [116]
Stored Values:     |  1  | |  2  | |  3  | |  4  | |  5  |
Index:                0       1       2       3       4
Formula: address(i) = base_address + (i * element_bytes) -> 100 + (i * 4)
```

#### B. Referential Array (How Python `list` Handles Mixed Types)
```text
Contiguous Array A (holds uniform memory addresses/pointers):
Index:   [  0  |  1  |  2  ]
Addrs:   [ 201 | 801 | 502 ]
            |     |     |
            v     |     v
      [201: 1]    |   [502: 3]
                  v
           [801: "hello"]
(Array A stays homogeneous because every slot holds an address, enabling heterogeneous objects at extra memory/pointer-hop cost.)
```

#### C. Dynamic Array Resize (Doubling Strategy)
```text
Step 1 (Full):      A (size=2, n=2): [ 1 | 2 ]   <-- append(3) arrives, n == size
Step 2 (Allocate):  B (size=4, n=2): [ _ | _ | _ | _ ]
Step 3 (Copy):      B (size=4, n=2): [ 1 | 2 | _ | _ ]  (copy A[0..n-1] to B)
Step 4 (Reassign):  A = B; A[2] = 3; n = 3 -> A: [ 1 | 2 | 3 | _ ]
```

*Note from video*: Using `sys.getsizeof(L)` shows Python `list` allocates in chunks (e.g., 72 bytes at 0 items, 104 bytes for 1..4 items, then growing again at 5th and 9th items, increasing capacity progressively rather than strictly doubling forever to avoid wasting memory on huge lists).

### 3. Operations Complexity Table (`MeraList`)
*(Time complexities marked "Added by AI, not from the video" were not formally stated in Big-O form during Chapter 2, though the video demonstrates the loops and copying.)*

| Operation | Code Method | Time Complexity | Notes |
| :--- | :--- | :--- | :--- |
| Length | `__len__(self)` | `O(1)` *(Added by AI, not from the video)* | Returns `self.n` directly |
| Index read | `__getitem__(self, index)` | `O(1)` | Direct C-array offset access |
| Append | `append(self, item)` | `O(1)` amortized, `O(n)` worst-case on resize *(Added by AI, not from the video)* | Copies `n` elements when `n == size` |
| Resize | `__resize(self, new_capacity)` | `O(n)` *(Added by AI, not from the video)* | Allocates `B` and copies `n` items |
| Pop last | `pop(self)` | `O(1)` *(Added by AI, not from the video)* | Prints last item and decrements `n` |
| Clear | `clear(self)` | `O(1)` *(Added by AI, not from the video)* | Resets `n = 0, size = 1` |
| Search | `find(self, item)` | `O(n)` *(Added by AI, not from the video)* | Linear scan over `0..n-1` |
| Insert at `pos` | `insert(self, pos, item)` | `O(n)` *(Added by AI, not from the video)* | Right-shifts elements `n..pos+1` |
| Delete at `pos` | `__delitem__(self, pos)` | `O(n)` *(Added by AI, not from the video)* | Left-shifts elements `pos..n-2` |
| Remove value | `remove(self, item)` | `O(n)` *(Added by AI, not from the video)* | Calls `find` then `__delitem__` |
| String repr | `__str__(self)` | `O(n^2)` due to string `+` in loop *(Added by AI, not from the video)* | Builds comma-separated string |

### 4. Code in Small Chunks with Line-by-Line Explanation
*(Exact code from `dynamic_arrays.md`)*

#### Chunk 1: Setup & `ctypes` C-Array Creation
```python
import ctypes

class MeraList:

  def __init__(self):
    self.size = 1
    self.n = 0
    # create a C type ka array with size -> self.size
    self.A = self.__make_array(self.size)

  def __make_array(self,capacity):
    # referential array(C type)
    return (capacity*ctypes.py_object)()
```
- `import ctypes`: Imports Python's C-compatible types library to allocate low-level C arrays.
- `self.size = 1`: Tracks total allocated capacity of the underlying array (starts at 1).
- `self.n = 0`: Tracks how many items are currently stored in the list.
- `self.A = self.__make_array(self.size)`: Allocates the initial capacity-1 referential C array.
- `(capacity*ctypes.py_object)()`: Creates a fixed-size C array holding `capacity` Python object pointers.

#### Chunk 2: `__len__`, `__resize`, and `append`
```python
  def __len__(self):
    return self.n

  def append(self,item):
    # check if vacant
    if self.n == self.size:
      # array is full -> resize
      self.__resize(self.size*2)

    self.A[self.n] = item
    self.n = self.n + 1

  def __resize(self,new_capacity):
    # create a new array with new capacity
    B = self.__make_array(new_capacity)
    self.size = new_capacity
    # copy the content of old array to new one
    for i in range(self.n):
      B[i] = self.A[i]
    # reassign A
    self.A = B
```
- `__len__`: Enables `len(L)` by returning `self.n`.
- `if self.n == self.size`: Checks whether the array is completely full before appending.
- `self.__resize(self.size*2)`: Doubles capacity by allocating `B`, updating `self.size`, copying `0..n-1` from `A` to `B`, and pointing `self.A = B`.
- `self.A[self.n] = item`: Places the new element at index `self.n` (the next free slot).
- `self.n = self.n + 1`: Increments the active element count.

#### Chunk 3: `__str__` and `__getitem__`
```python
  def __str__(self):
    result = ''
    for i in range(self.n):
      result = result + str(self.A[i]) + ','

    return '[' + result[:-1] + ']'

  def __getitem__(self,index):

    if 0<= index < self.n:
      return self.A[index]
    else:
      return 'IndexError'
```
- `__str__`: Loops `0..n-1`, concatenates `str(self.A[i]) + ','`, and slices `result[:-1]` to drop the trailing comma inside `[` and `]`.
- `__getitem__`: Enables `L[index]` if `0 <= index < self.n`; otherwise returns `'IndexError'`.

#### Chunk 4: `pop`, `clear`, and `find`
```python
  def pop(self):
    if self.n == 0:
      return 'Empty List'
    print(self.A[self.n-1])
    self.n = self.n - 1

  def clear(self):
    self.n = 0
    self.size = 1

  def find(self,item):

    for i in range(self.n):
      if self.A[i] == item:
        return i
    return 'ValueError - not in list'
```
- `pop`: Checks `self.n == 0`, prints the last item (`self.A[self.n-1]`), and reduces `self.n` by 1 so the last slot is logically ignored.
- `clear`: Resets `self.n = 0` and `self.size = 1`.
- `find`: Scans indices `0..n-1`; returns the first matching index `i`, or `'ValueError - not in list'` if not found.

#### Chunk 5: `insert`, `__delitem__`, and `remove`
```python
  def insert(self,pos,item):

    if self.n == self.size:
      self.__resize(self.size*2)

    for i in range(self.n,pos,-1):
      self.A[i] = self.A[i-1]

    self.A[pos] = item
    self.n = self.n + 1

  def __delitem__(self,pos):
    # delete pos wala item
    if 0<= pos < self.n:
      for i in range(pos,self.n-1):
        self.A[i] = self.A[i+1]

      self.n = self.n - 1

  def remove(self,item):
    # search and get pos
    pos = self.find(item)
    if type(pos) == int:
      # delete
      self.__delitem__(pos)
    else:
      return pos
```
- `insert`: Resizes if full, then loops backward from `self.n` down to `pos + 1` shifting each item right (`A[i] = A[i-1]`) before placing `item` at `A[pos]` and incrementing `self.n`.
- `__delitem__`: Supports `del L[pos]`; if `0 <= pos < self.n`, loops forward from `pos` to `self.n - 2` shifting each item left (`A[i] = A[i+1]`) and decrements `self.n`.
- `remove`: Calls `self.find(item)`; if an integer index is returned, delegates deletion to `self.__delitem__(pos)`, otherwise returns the error string.

### 5. Trace Table (Resizing & Inserting)
Starting from `L = MeraList()`, trace `append(1)`, `append('hello')`, `append(False)`, `append(4.5)`, then `insert(1, 100)`:

| Operation | `n` (before) | `size` (before) | Resize? | Shift / Action | Array `A` Contents (`_` = unused) | `n` (after) | `size` (after) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `__init__()` | - | - | No | Allocate C-array size 1 | `[_]` | `0` | `1` |
| `append(1)` | `0` | `1` | No (`0 != 1`) | `A[0] = 1` | `[1]` | `1` | `1` |
| `append('hello')` | `1` | `1` | Yes (`1 -> 2`) | Copy `[1]` to `B`, `A[1] = 'hello'` | `[1, 'hello']` | `2` | `2` |
| `append(False)` | `2` | `2` | Yes (`2 -> 4`) | Copy `[1, 'hello']` to `B`, `A[2] = False` | `[1, 'hello', False, _]` | `3` | `4` |
| `append(4.5)` | `3` | `4` | No (`3 != 4`) | `A[3] = 4.5` | `[1, 'hello', False, 4.5]` | `4` | `4` |
| `insert(1, 100)` | `4` | `4` | Yes (`4 -> 8`) | Copy `0..3` to `B`; shift `i=4,3,2`: `A[4]=4.5, A[3]=False, A[2]='hello'`; `A[1]=100` | `[1, 100, 'hello', False, 4.5, _, _, _]` | `5` | `8` |

### 6. Common Bugs (Conceptual & Original Notebook Bugs)
- **Conceptual: Forward loop during `insert`**: Shifting left-to-right overwrites adjacent values instead of preserving them; you must loop backward (`range(self.n, pos, -1)`).
- **Conceptual: Forgetting `self.n -= 1` in `pop` or `__delitem__`**: Leaves duplicate trailing elements visible.
- **Original Bug 1 (`insert` missing bounds check)**: Passing `pos < 0` or `pos > self.n` crashes `ctypes` (`IndexError: invalid index`) or leaves uninitialized NULL slots between `n` and `pos`.
- **Original Bug 2 (`pop` prints instead of returning)**: `pop()` calls `print(self.A[self.n-1])` and returns `None` instead of returning the popped value like Python's `list.pop()`.
- **Original Bug 3 (`clear` does not reallocate `self.A`)**: `clear()` sets `self.n = 0` and `self.size = 1` without resetting `self.A = self.__make_array(1)`, keeping old object references alive in `self.A` until the second append triggers `__resize(2)`.
- **Original Bug 4 (`__delitem__` silent on invalid index)**: Out-of-range indices are silently ignored instead of raising/returning `'IndexError'`.
- **Original Bug 5 (`__str__` omits quotes for strings)**: Uses `str(self.A[i])`, printing `[1,hello,False]` rather than `[1, 'hello', False]`.

### 7. Rebuild-From-Memory Practice

Fill in the blanks (`___`):

```python
import ctypes

class MeraList:
  def __init__(self):
    self.size = ___
    self.n = ___
    self.A = self.__make_array(___)

  def append(self, item):
    if ___ == ___:
      self.__resize(___)
    self.A[___] = item
    self.n += 1

  def __resize(self, new_capacity):
    B = self.__make_array(new_capacity)
    self.size = ___
    for i in range(___):
      B[i] = ___
    self.A = ___

  def insert(self, pos, item):
    if self.n == self.size:
      self.__resize(self.size * 2)
    for i in range(___, ___, ___):
      self.A[i] = self.A[___]
    self.A[pos] = item
    self.n += 1

  def __delitem__(self, pos):
    if 0 <= pos < self.n:
      for i in range(___, ___):
        self.A[i] = self.A[___]
      self.n -= 1
```

<details>
<summary>Answer Key</summary>

- `__init__`: `1`, `0`, `self.size`
- `append`: `self.n`, `self.size`, `self.size * 2`, `self.n`
- `__resize`: `new_capacity`, `self.n`, `self.A[i]`, `B`
- `insert`: `self.n`, `pos`, `-1`, `i - 1`
- `__delitem__`: `pos`, `self.n - 1`, `i + 1`

</details>

### 8. C++ Comparison
- **Added by AI, not from the video**: C++'s `std::vector<T>` stores values contiguously by default (not object pointers like Python's referential `list`), giving better cache locality and lower memory overhead while similarly doubling (or growing by 1.5x) on reallocation.

### 9. Runnable Test Driver Output (`01_dynamic_array_meralist.py`)
Verified by running `python c:\Users\Nidhi\Downloads\python\code\video2\01_dynamic_array_meralist.py`:

```text
Initial: [] len: 0
After appends: [1,hello,False,4.5] len: 4
L[1]: hello
L[10]: IndexError
find('hello'): 1
find(999): ValueError - not in list
After insert(1, 100): [1,100,hello,False,4.5] len: 5
After del L[2]: [1,100,False,4.5] len: 4
After remove(False): [1,100,4.5]
remove(999): ValueError - not in list
4.5
After pop(): [1,100] len: 2
After clear(): [] len: 0
pop() on empty: Empty List
```

---

## Glossary
- **Algorithmic Complexity**: Measurement of how an algorithm's time or space requirements scale with input size.
- **Big-O Notation**: Upper bound on runtime growth after dropping constants and lower-order terms.
- **Static Array**: Fixed-size contiguous memory block storing items of the same data type.
- **Referential Array**: Contiguous array storing memory addresses (pointers) to objects stored elsewhere in memory.
- **Dynamic Array**: Resizable array abstraction built over static arrays by allocating larger arrays (e.g., `2 * size`) and copying elements.
- **Magic (Dunder) Methods**: Python methods like `__len__`, `__str__`, `__getitem__`, and `__delitem__` that power built-in syntax (`len()`, `print()`, `[]`, `del`).
- **`ctypes.py_object`**: Python `ctypes` type representing a C pointer to any Python object (`PyObject*`).

---

## Self-Test Questions

1. **Why do two nested loops over arrays `A` and `B` have complexity `O(A * B)` rather than `O(n^2)`?**
   - **Answer**: Because `A` and `B` can have completely different lengths; the outer loop runs `len(A)` times and the inner loop runs `len(B)` times.
2. **In `MeraList.__str__`, why does `return '[' + result[:-1] + ']'` work even when the list is empty?**
   - **Answer**: When `self.n == 0`, the loop does not run, `result` stays `''`, and `''[:-1]` evaluates to `''`, returning `'[]'`.
3. **Why is `insert` in a dynamic array slower than `append`?**
   - **Answer**: `append` writes directly at `self.A[self.n]` (only copying on resize), whereas `insert` must shift elements from `pos` onward one index to the right on every insertion near the front or middle.

---

## VERIFY THIS
- **Practice question count (`[00:07:06]`, `[00:55:53]`)**: Nitish states "18 problems", while ~16 distinct problems are clearly audible/segmented in the auto-captions; a couple of quick questions may have been skipped or merged in the captions between `t=3542` and `t=4958`.
- **Auto-caption glitch at `[00:59:02 | t=3542]`**: Auto-captions say "लीनियर सर्च फंक्शन" ("linear search function"), but Nitish immediately describes `intToStr` converting integer `123` to string `'123'` using `% 10` and `// 10`. Verify the slide title in the video.
- **Inner constant loop bound at `[01:10:44 | t=4244]`**: Transcript explains the 3rd innermost loop runs a constant number of times (giving `O(n^2)`), but the exact constant bound (e.g., `range(10)`) is only visible on screen.
- **Recurrence at `[01:23:13 | t=4993]`**: Auto-captions mention `2` was written on the slide originally and Nitish changed it to `3` (`T(n) = 3*T(n-1)`). Verify slide vs. spoken correction in the video.
- **Recurrence at `[01:27:42 | t=5262]`**: `T(n) = 2*T(n-1) - 1` evaluates to `O(1)` only if the base case is `T(0) = 1` (since `2(1)-1 = 1` constantly); verify the exact base case shown on the slide.
- **Notebook execution order in `dynamic_arrays.md`**: Cells 4-9 show mismatched outputs (`print(L)` prints `[1,False]` right after appending 4 items, and Cell 7 overwrites `L = [10,20,30]`) because cells were run out of order in Jupyter before saving.
- **Original `MeraList` bugs in `dynamic_arrays.md`**: `pop()` prints instead of returning; `insert()` lacks bounds validation (`pos < 0` or `pos > n`); `clear()` does not reallocate `self.A`; `__delitem__()` ignores invalid indices silently.


---

# Video 2, Part 2: Linked Lists

Source: CampusX DSA using Python (`f9Aje_cN_CY`), `02:49:52` to `05:06:27`, and `Linked_List.md`.
Code file: [02_linked_list.py](file:///c:/Users/Nidhi/Downloads/python/code/video2/02_linked_list.py)

---

## Section Timestamps

- `[02:50:05 | t=10205]` Linked List overview and node structure (data + next address).
- `[02:53:09 | t=10389]` Why use Linked Lists vs Arrays (write speed, memory waste, building stacks/queues).
- `[03:01:09 | t=10869]` Lecture plan, non-contiguous memory, and classroom movie-seat analogy.
- `[03:08:32 | t=11312]` Writing the `Node` class and linking nodes manually.
- `[03:14:22 | t=11662]` Creating the `LinkedList` class (`__init__`, `__len__`).
- `[03:18:53 | t=11933]` Roadmap of LinkedList operations: insert, traverse, delete, search.
- `[03:20:46 | t=12046]` Insertion from head (`insert_head`).
- `[03:24:55 | t=12295]` Traversal and string formatting (`traverse` / `__str__`).
- `[03:31:54 | t=12714]` Insertion at tail (`append`) and empty-list check.
- `[03:41:56 | t=13316]` Insertion after a given value (`insert_after`) and pointer-order rule.
- `[03:54:19 | t=14059]` Clearing the list (`clear`) and deleting the head (`delete_head`).
- `[03:58:29 | t=14309]` Deleting from tail (`pop`) with single-node and empty-list edge cases.
- `[04:07:23 | t=14843]` Deleting by value (`remove`) with head, not-found, and empty-list guards.
- `[04:19:33 | t=15573]` Searching by value (`search`) and indexing (`__getitem__`).
- `[04:25:15 | t=15915]` Final comparison: when to choose Arrays vs Linked Lists.
- `[04:27:03 | t=16023]` Practice problems intro and recursion MCQ trace (`fun(head)`).
- `[04:34:24 | t=16464]` Practice Problem 1: Replace maximum node (`replace_max`).
- `[04:39:12 | t=16752]` Practice Problem 2: Sum of odd-position nodes (`sum_odd_nodes`).
- `[04:42:27 | t=16947]` Practice Problem 3: In-place reversal (`reverse`).
- `[04:53:32 | t=17612]` Practice Problem 4: String pattern transformation (`change_sentence`).

---

## 1. Definition & When to Use

A Linked List is a linear collection of `Node` objects stored in non-contiguous memory, where each node holds `data` and a `next` reference to the following node.
Use it for write-heavy workloads (frequent insertions and deletions, especially at the head) or when building stacks, queues, doubly linked lists, and circular linked lists without resizing waste.

---

## 2. Diagram Spec

### Node Chain

```text
self.head
   |
   v
+------+------+      +------+------+      +------+------+
|  1   |  *---+----->|  2   |  *---+----->|  3   | None |
+------+------+      +------+------+      +------+------+
  addr: ~500           addr: ~613           addr: ~905
```

- First node is `head`.
- Last node is `tail` (identified by `next == None`).
- Nodes sit in fragmented (non-contiguous) memory.

### Operation Diagram: `insert_head(4)` on `1 -> 2 -> 3`

```text
Before:
  self.head -> [1 | *] -> [2 | *] -> [3 | None]

Step 1: new_node = Node(4)
  new_node -> [4 | None]

Step 2: new_node.next = self.head
  new_node -> [4 | *] -> [1 | *] -> [2 | *] -> [3 | None]
                          ^
                      self.head

Step 3: self.head = new_node, self.n += 1
  self.head -> [4 | *] -> [1 | *] -> [2 | *] -> [3 | None]
```

---

## 3. Operations Complexity Table

| Operation | Method | Time Complexity | Space Complexity | Notes |
| --- | --- | --- | --- | --- |
| Insert at head | `insert_head(value)` | `O(1)` | `O(1)` | Reassigns 2 pointers and `n`. |
| Append at tail | `append(value)` | `O(n)` | `O(1)` | Loops `curr.next != None` (no tail pointer kept). |
| Insert after value | `insert_after(after, value)` | `O(n)` | `O(1)` | Linear scan to find `after`. |
| Delete head | `delete_head()` | `O(1)` | `O(1)` | Moves `self.head` to `self.head.next`. |
| Delete tail | `pop()` | `O(n)` | `O(1)` | Stops at 2nd-last node (`curr.next.next != None`). |
| Remove by value | `remove(value)` | `O(n)` | `O(1)` | Stops 1 node before target (`curr.next.data == value`). |
| Search by value | `search(item)` | `O(n)` | `O(1)` | Returns 0-based index or `'Not Found'`. |
| Index lookup | `__getitem__(index)` | `O(n)` | `O(1)` | Walks from `head` until `pos == index`. |
| Traverse / Print | `__str__()` | `O(n)` | `O(n)` | Visits every node; builds output string. |
| Clear | `clear()` | `O(1)` | `O(1)` | Resets `self.head = None` and `self.n = 0`. |

---

## 4. Exact Code with Line-by-Line Explanation

### 4.1 `Node` and Manual Linking (`Linked_List.md` Cells 1-6)

```python
class Node:

  def __init__(self,value):
    self.data = value
    self.next = None
```

- `self.data = value`: stores the payload (int, string, float, etc.).
- `self.next = None`: defaults the link pointer to `None` (no next node yet).

```python
a = Node(1)
b = Node(2)
c = Node(3)
a.next = b
b.next = c
```

- Creates three independent `Node` objects.
- `a.next = b` and `b.next = c` link them into `1 -> 2 -> 3 -> None`.

### 4.2 `LinkedList.__init__`, `__len__`, and `insert_head`

```python
class LinkedList:

  def __init__(self):
    # Empty Linked List
    self.head = None
    # no of nodes in the LL
    self.n = 0

  def __len__(self):
    return self.n

  def insert_head(self,value):
    # new node
    new_node = Node(value)
    # create connection
    new_node.next = self.head
    # reassign head
    self.head = new_node
    # increment n
    self.n = self.n + 1
```

- `self.head = None`: marks an empty list.
- `self.n = 0`: tracks node count so `len(L)` runs in `O(1)`.
- `new_node.next = self.head`: links the new node to the current head first so the existing chain is not lost.
- `self.head = new_node`: updates `head` to the new first node.
- `self.n = self.n + 1`: updates the node count.

### 4.3 Traversal (`__str__`) and `append`

```python
  def __str__(self):
    curr = self.head
    result = ''

    while curr != None:
      result = result + str(curr.data) + '->'
      curr = curr.next

    return result[:-2]
```

- `curr = self.head`: starts at the first node.
- `while curr != None:`: runs through every node including the tail, stopping only after passing `tail.next` (`None`).
- `return result[:-2]`: strips the trailing `'->'` (returns `''` when empty).

```python
  def append(self,value):
    new_node = Node(value)

    if self.head == None:
      # empty
      self.head = new_node
      self.n = self.n + 1
      return

    curr = self.head

    while curr.next != None:
      curr = curr.next

    # you are at the last node
    curr.next = new_node
    self.n = self.n + 1
```

- `if self.head == None:`: handles an empty list because `curr.next` would fail on `None`.
- `while curr.next != None:`: stops ON the last node (`tail`) rather than stepping past it onto `None`.
- `curr.next = new_node`: attaches the new tail.

### 4.4 `insert_after` and `clear`

```python
  def insert_after(self,after,value):
    new_node = Node(value)
    curr = self.head

    while curr != None:
      if curr.data == after:
        break
      curr = curr.next

    if curr != None:
      new_node.next = curr.next
      curr.next = new_node
      self.n = self.n + 1
    else:
      return 'Item not found'

  def clear(self):
    self.head = None
    self.n = 0
```

- Loop breaks as soon as `curr.data == after`.
- `if curr != None:`: confirms `after` was found before touching pointers.
- `new_node.next = curr.next` MUST run before `curr.next = new_node` so the remainder of the list is not orphaned.
- Note: `new_node = Node(value)` runs even if `after` is missing.

### 4.5 Deletions: `delete_head`, `pop`, and `remove`

```python
  def delete_head(self):
    if self.head == None:
      # empty
      return 'Empty LL'

    self.head = self.head.next
    self.n = self.n - 1
```

- Returns `'Empty LL'` if empty.
- Otherwise moves `self.head` one step forward and decrements `self.n`.

```python
  def pop(self):
    if self.head == None:
      # empty
      return 'Empty LL'

    curr = self.head

    # kya linked list me 1 item hai?
    if curr.next == None:
      # head hi hoga(delete from head)
      return self.delete_head()

    while curr.next.next != None:
      curr = curr.next

    # curr -> 2nd last node
    curr.next = None
    self.n = self.n - 1
```

- Empty check prevents `curr.next` on `None`.
- Single-node check (`if curr.next == None:`) delegates to `delete_head()`, because `curr.next.next` would fail on a 1-node list.
- `while curr.next.next != None:` stops at the second-to-last node, then cuts off the tail with `curr.next = None`.

```python
  def remove(self,value):
    if self.head == None:
      return 'Empty LL'

    if self.head.data == value:
      # you want to remove the head node
      return self.delete_head()

    curr = self.head

    while curr.next != None:
      if curr.next.data == value:
        break
      curr = curr.next

    if curr.next == None:
      return 'Not Found'
    else:
      curr.next = curr.next.next
      self.n = self.n - 1
```

- Handles empty list first, then head match (`self.head.data == value`) because the loop looks ahead at `curr.next.data`.
- `while curr.next != None:` stops one node BEFORE the target node.
- If `curr.next == None`, the target was never found. Otherwise `curr.next = curr.next.next` bypasses the target node.

### 4.6 `search` and `__getitem__`

```python
  def search(self,item):
    curr = self.head
    pos = 0

    while curr != None:
      if curr.data == item:
        return pos
      curr = curr.next
      pos = pos + 1

    return 'Not Found'

  def __getitem__(self,index):
    curr = self.head
    pos = 0

    while curr != None:
      if pos == index:
        return curr.data
      curr = curr.next
      pos = pos + 1

    return 'IndexError'
```

- `search` returns the 0-based index when `curr.data == item`, or `'Not Found'`.
- `__getitem__` supports `L[index]` by counting `pos` from `0`.
- **Repo Bug Flag**: `__getitem__` returns the string `'IndexError'` instead of `raise IndexError`. Iterating with `for x in L:` causes an infinite loop in Python because Python expects `IndexError` to terminate `__getitem__`-based iteration. Negative indices also return `'IndexError'`.

---

## 5. Trace Tables

### 5.1 Trace Table: `insert_head` on empty list (`1`, then `2`, then `3`)

| Call | `new_node` | `new_node.next` before | `new_node.next = self.head` | `self.head` after | `self.n` | List state |
| --- | --- | --- | --- | --- | --- | --- |
| Start | - | - | - | `None` | `0` | empty |
| `insert_head(1)` | `Node(1)` | `None` | `None` | `Node(1)` | `1` | `1` |
| `insert_head(2)` | `Node(2)` | `None` | `Node(1)` | `Node(2)` | `2` | `2->1` |
| `insert_head(3)` | `Node(3)` | `None` | `Node(2)` | `Node(3)` | `3` | `3->2->1` |

### 5.2 Trace Table: In-place `reverse()` on `2 -> 4 -> 6 -> 8`

| Step | `prev_node` (start of iter) | `curr_node` (start of iter) | `next_node = curr_node.next` | `curr_node.next = prev_node` | `prev_node` (end) | `curr_node` (end) |
| --- | --- | --- | --- | --- | --- | --- |
| Init | `None` | `2` | - | - | `None` | `2` |
| Iter 1 | `None` | `2` | `4` | `2 -> None` | `2` | `4` |
| Iter 2 | `2` | `4` | `6` | `4 -> 2` | `4` | `6` |
| Iter 3 | `4` | `6` | `8` | `6 -> 4` | `6` | `8` |
| Iter 4 | `6` | `8` | `None` | `8 -> 6` | `8` | `None` |
| Exit | `8` | `None` | - | `self.head = prev_node` (`8`) | - | - |

Final list: `8 -> 6 -> 4 -> 2 -> None`.

---

## 6. Common Bugs

1. **Wrong pointer order (lost pointers)**:
   - In `insert_head`: setting `self.head = new_node` before `new_node.next = self.head` loses the entire existing list.
   - In `insert_after`: setting `curr.next = new_node` before `new_node.next = curr.next` loses all nodes after `curr`.
   - In `reverse`: updating `curr_node.next = prev_node` before saving `next_node = curr_node.next` breaks forward traversal; updating `curr_node = next_node` before `prev_node = curr_node` makes `prev_node` jump forward incorrectly.
2. **Empty Linked List (`self.head == None`)**:
   - `append`, `delete_head`, `pop`, `remove`, `replace_max`, and `mcq_fun` crash with `AttributeError` if they access `.next` or `.data` without checking `None` first.
   - Note: `replace_max` in the video and `mcq_fun` lack an empty-list guard.
3. **Single-node edge case in `pop()`**:
   - `while curr.next.next != None:` raises `AttributeError: 'NoneType' object has no attribute 'next'` when `len(L) == 1`, unless `if curr.next == None: return self.delete_head()` is checked first.
4. **Missing `None` check after search loops**:
   - In `insert_after`: if `after` is missing, the loop exits with `curr == None`; without `if curr != None:`, `curr.next` crashes.
   - In `change_sentence`: if `*` or `/` is at the tail (or double markers at the tail), `temp.next.data` or `temp.next.next.data` crashes with `AttributeError`.
5. **Stopping condition off-by-one**:
   - Stop past tail (visit all nodes): `while curr != None:`
   - Stop at tail: `while curr.next != None:`
   - Stop at 2nd-last node: `while curr.next.next != None:`
6. **Stale node counter `self.n` and `__getitem__` string return**:
   - `change_sentence` skips nodes without decrementing `self.n`, leaving `len(L)` wrong.
   - `__getitem__` in `Linked_List.md` returns `'IndexError'` instead of raising `IndexError`.

---

## 7. Rebuild from Memory

### Blanked Code

```python
class LinkedList:
  def __init__(self):
    self.head = ___1___
    self.n = ___2___

  def insert_head(self, value):
    new_node = Node(value)
    new_node.next = ___3___
    ___4___ = new_node
    self.n += 1

  def pop(self):
    if self.head == None:
      return 'Empty LL'
    curr = self.head
    if ___5___:
      return self.delete_head()
    while ___6___:
      curr = curr.next
    curr.next = None
    self.n -= 1

  def reverse(self):
    prev_node = None
    curr_node = self.head
    while curr_node != None:
      next_node = ___7___
      ___8___ = prev_node
      prev_node = curr_node
      curr_node = ___9___
    self.head = ___10___
```

### Answers

1. `None`
2. `0`
3. `self.head`
4. `self.head`
5. `curr.next == None`
6. `curr.next.next != None`
7. `curr_node.next`
8. `curr_node.next`
9. `next_node`
10. `prev_node`

---

## 8. Arrays vs Linked Lists Comparison

| Feature | Array (Static / Dynamic) | Linked List |
| --- | --- | --- |
| Memory layout | Contiguous block (`base + i * size`) | Non-contiguous (nodes linked by pointers) |
| Read / Index access | `O(1)` random access | `O(n)` sequential traversal |
| Write at start (insert/delete head) | `O(n)` due to shifting | `O(1)` pointer update |
| Memory overhead | Doubling in dynamic arrays wastes unused slots | Extra memory per node for `next` pointer; no pre-allocation waste |
| Building other DS | Less flexible for dynamic pointer structures | Natural base for stacks, queues, doubly/circular lists |
| Best workload | Read-heavy / index-heavy tasks | Write-heavy tasks (e.g., to-do list, frequent edits) |

---

## 9. One-Line C++ Pointer Representation

> Added by AI, not from the video:
> `struct Node { int data; Node* next; }; Node* head = new Node{1, new Node{2, nullptr}};`

---

## 10. Practice Problems & Recursion MCQ

### 10.1 Recursion MCQ (`04:28:40`)

Reconstructed from Nitish's verbal trace on `1 -> 2 -> 3 -> 4 -> 5`:

```python
def mcq_fun(head):
    if head.next != None:
        print(head.data, end=' ')
        mcq_fun(head.next)
        print(head.data, end=' ')
```

- Output for `1 -> 2 -> 3 -> 4 -> 5`: `1 2 3 4 4 3 2 1 `.
- Why: calls go down `1 -> 2 -> 3 -> 4`, stop when `head` is `5` (`5.next == None`), then unwind and print `4 3 2 1`.
- Note: A second MCQ was mentioned at `04:28:40` ("these two MCQs"), but only this first one appeared in the transcript.

### 10.2 Replace Maximum Value (`04:34:24`)

```python
def replace_max(self, value):
    temp = self.head
    max_node = temp
    while temp != None:
        if temp.data > max_node.data:
            max_node = temp
        temp = temp.next
    max_node.data = value
```

- Finds the node with the largest `data` and overwrites `max_node.data = value`.
- Example: `6 -> 5 -> 4 -> 7` with `replace_max(17)` becomes `6 -> 5 -> 4 -> 17`.
- Bug: crashes on an empty list (`max_node` is `None`).

### 10.3 Sum of Odd-Position Nodes (`04:39:12`)

```python
def sum_odd_nodes(self):
    temp = self.head
    counter = 0
    result = 0
    while temp != None:
        if counter % 2 != 0:
            result = result + temp.data
        counter += 1
        temp = temp.next
    print(result)
```

- Uses 0-based `counter`. Adds `temp.data` when `counter % 2 != 0`.
- Example: `3 -> 5 -> 6 -> 8 -> 9` sums index `1` (`5`) and index `3` (`8`) = `13`.

### 10.4 In-Place Reversal (`04:42:27`)

```python
def reverse(self):
    prev_node = None
    curr_node = self.head
    while curr_node != None:
        next_node = curr_node.next
        curr_node.next = prev_node
        prev_node = curr_node
        curr_node = next_node
    self.head = prev_node
```

- Reverses all links using three pointers (`prev_node`, `curr_node`, `next_node`) without creating a new list.
- Safe on empty and 1-node lists.

### 10.5 String Pattern Transformation (`04:53:32`)

```python
def change_sentence(self):
    temp = self.head
    while temp != None:
        if temp.data == '*' or temp.data == '/':
            temp.data = ' '
            if temp.next.data == '*' or temp.next.data == '/':
                temp.next.next.data = temp.next.next.data.upper()
                temp.next = temp.next.next
        temp = temp.next
```

- Rule 1: A single `*` or `/` becomes `' '`.
- Rule 2: Two consecutive `*` or `/` become `' '`, skip the second marker, and uppercase the next character.
- Bugs: crashes if `*` or `/` appears at the tail (`temp.next` is `None` or `temp.next.next` is `None`), and does not decrement `self.n`.

---

## 11. Glossary

- **Node**: Object containing `data` and a `next` reference to another node.
- **Head**: Reference (`self.head`) to the first node of the linked list (`None` when empty).
- **Tail**: Last node of the linked list, whose `next` pointer is `None`.
- **Traversal**: Walking sequentially from `head` through `.next` pointers until `None`.
- **In-place reversal**: Reversing node links by reassigning `.next` pointers without allocating a new list.
- **Non-contiguous memory**: Memory locations scattered across RAM rather than placed side-by-side.

---

## 12. Self-Test Questions

1. **Why must `new_node.next = self.head` run before `self.head = new_node` in `insert_head`?**
   - Answer: Reassigning `self.head` first overwrites the only reference to the existing chain, losing all prior nodes.
2. **Why does `pop()` handle `curr.next == None` separately before `while curr.next.next != None:`?**
   - Answer: On a 1-node list, `curr.next` is `None`, so checking `curr.next.next` raises `AttributeError`. Delegating to `delete_head()` safely removes the single node.
3. **Why does `for x in L:` hang on the repo's `LinkedList` class?**
   - Answer: `__getitem__` returns the string `'IndexError'` instead of raising `IndexError`, so Python's fallback sequence iterator never receives the stop signal.

---

## VERIFY THIS

1. **Second Recursion MCQ (`04:28:40`)**: Nitish mentions "these two MCQs", but only the `1 2 3 4 4 3 2 1` walkthrough appears in the transcript. Verify the second MCQ from the video frames if needed.
2. **Exact `mcq_fun` header & base case (`04:29:01`)**: Reconstructed as `if head.next != None:` from the verbal trace (`5` was not printed). Verify exact slide text in video.
3. **Auto-caption typo in `sum_odd_nodes` (`04:39:29`)**: Transcript caption reads `"30"` for `5 + 8`, which is `13` (Hindi "तेरह" mis-captioned).
4. **Exact input string in `change_sentence` (`04:55:53` - `05:05:52`)**: Transcript cuts between phrases (`The`, `sky`/`Sky`, `is`, `blue`/`Blue` with `*` and `/`). Verify the exact slide string in the video.
5. **Repo notebook Cell 11 & Cell 13 outputs (`Linked_List.md`)**: Cell 11 shows `4->4->1->2->3->2->3` (caused by re-running Jupyter cells out of order); a clean run of Cell 10 yields `4->2->3`. Cell 13 shows an empty output after `clear()` was invoked.
6. **Memory compaction / remove duplicates (`04:28:04`)**: Mentioned in the problem-set preview ("today and tomorrow"), not implemented inside this video segment.


---

# CampusX DSA Video 2, Part 3: Stacks & Queues (`05:06:27` - `06:46:14`)

Source transcript: `ch4_stack_queue.txt` (`[05:07:06 | t=18426]` to `[06:25:53 | t=23153]`).
Source notebooks: `stacks_using_linkedlists.md`, `stacks_using_arrays.md`, `queue_LL_implemetation.md`.
Extracted code:
- [03_stack_linked_list.py](file:///c:/Users/Nidhi/Downloads/python/code/video2/03_stack_linked_list.py)
- [04_stack_array.py](file:///c:/Users/Nidhi/Downloads/python/code/video2/04_stack_array.py)
- [05_queue_linked_list.py](file:///c:/Users/Nidhi/Downloads/python/code/video2/05_queue_linked_list.py)

---

## Section Index (Exact Timestamps)

- `[05:07:06 | t=18426]` Stack Concept, LIFO Principle, and Mess-Plates Analogy
- `[05:08:19 | t=18499]` Core Stack Operations (`push`, `pop`, `peek`, `size`)
- `[05:10:10 | t=18610]` Stack via Linked List Concept (All Operations at Head / `top`)
- `[05:12:08 | t=18728]` Coding `Stack` Using Linked List (`Node`, `is_empty`, `push`, `traverse`, `peek`, `pop`)
- `[05:22:10 | t=19330]` Stack Problem 1: Reverse a String (`O(n)` Time, `O(n)` Space Warning)
- `[05:30:10 | t=19810]` Stack Problem 2: Text Editor Undo and Redo Using Two Stacks
- `[05:38:58 | t=20338]` Stack Problem 3: Celebrity Problem (`O(n)` Pairwise Elimination)
- `[05:59:16 | t=21556]` Stack Problem 4: Balanced Parentheses Validation (4 Edge Cases)
- `[06:07:02 | t=22022]` Stack via Fixed-Size Array Simulation (and Python `list` Mapping)
- `[06:20:47 | t=22847]` Queue Concept, FIFO Principle, and Ticket-Line Analogy
- `[06:23:07 | t=22987]` Why Queue Needs Two Pointers (`front` and `rear`) for `O(1)` Ops
- `[06:25:53 | t=23153]` Queue Using Linked List Start (Transcript Ends Here)

> **Transcript Gap Notice:** `ch4_stack_queue.txt` ends at `[06:25:53 | t=23153]`. The remaining portion (`06:25:53` - `06:46:14`), covering the spoken Queue Linked List walkthrough, Queue using 2 stacks explanation, and Recursion MCQs, is not in the transcript file. Queue LL code and 2-stack Queue code below come from `queue_LL_implemetation.md` and `stacks_using_linkedlists.md`.

---

## Part A: Stack

### 1. Definition & When to Use
A **Stack** is a linear data structure that follows **LIFO (Last In, First Out)**: the last item inserted is the first item removed.
All insertions and deletions happen at one end called `top`, just like stacking and taking plates at a mess counter.

**When to use:**
- Undo/redo histories (two stacks: undo stack and redo stack).
- Syntax and bracket matching (`()`, `{}`, `[]`).
- Eliminating pairs in `O(n)` time (such as the Celebrity Problem).
- Reversing sequence order (though in-place two-pointer swap is preferred over stack for strings due to `O(n)` extra memory).

---

### 2. Diagram Spec: Base Structure
Rotate a singly linked list 90 degrees vertically so its `head` sits at the top and is named `top`:

```text
  top ---> [ 5 | next ]
                 |
                 v
           [ 4 | next ]
                 |
                 v
           [ 3 | None ]   (tail, never touched)
```

For a fixed-size array of capacity `3`:

```text
Index:     0      1      2
Array:  [  4  |  5  | None ]
                 ^
                top = 1     (empty when top == -1; full when top == size - 1)
```

---

### 3. Diagram Spec: `push` and `pop`

**Linked List `push(6)`** (3 steps at head):
1. Create `new_node = Node(6)`.
2. Point `new_node.next = self.top`.
3. Update `self.top = new_node`.

```text
Before: top ---> [5] -> [4] -> [3] -> None
Step 2: [6] ---> [5] -> [4] -> [3] -> None   (new_node.next = self.top)
Step 3: top ---> [6] -> [5] -> [4] -> [3] -> None
```

**Linked List `pop()`** (at head):
1. If `self.top is None`, return `"Stack Empty"`.
2. Save `data = self.top.data`.
3. Move `self.top = self.top.next` and return `data`.

**Fixed Array `push(value)` / `pop()`**:
- `push`: If `top == size - 1`, return `"Overflow"`. Else increment `top += 1`, then write `stack[top] = value`.
- `pop`: If `top == -1`, return `"Empty"`. Else read `stack[top]` and decrement `top -= 1` (old value stays in array memory until overwritten).

---

### 4. Stack Operations Complexity Table

| Operation | Linked List `Stack` | Fixed Array `Stack` | Notes |
| :--- | :--- | :--- | :--- |
| `push(value)` | `O(1)` | `O(1)` | Insert at `top` |
| `pop()` | `O(1)` | `O(1)` | Remove/decrement `top` |
| `peek()` | `O(1)` | `O(1)` (not in repo array class) | Read `top` without removing |
| `is_empty()` | `O(1)` | `O(1)` (`top == -1`) | Checks empty state |
| `size()` | `O(n)` in repo | `O(1)` (`top + 1`) | LL `size()` traverses all nodes; caching a counter makes it `O(1)` (Added by AI, not from the video) |
| `traverse()` | `O(n)` | `O(n)` | Loops from `top` to end (LL) or `0..top` (Array) |

---

### 5. Stack Code in Small Chunks (Line-by-Line)

#### Chunk 1: `Node` and `Stack` Linked List Setup (`03_stack_linked_list.py`)
```python
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
```
- `self.data = value`: stores the node's payload.
- `self.next = None`: initializes the pointer to the node below it.
- `self.top = None`: marks an empty stack (equivalent to `head` in a linked list).

#### Chunk 2: `push`, `pop`, `is_empty`, `peek`, `traverse`, `size`
```python
    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return "Stack Empty"
        else:
            data = self.top.data
            self.top = self.top.next
            return data

    def is_empty(self):
        return self.top == None

    def peek(self):
        if self.top is None:
            return "Stack Empty"
        else:
            return self.top.data
```
- `new_node = Node(value)`: allocates a new node.
- `new_node.next = self.top`: links the new node to the current top node.
- `self.top = new_node`: promotes the new node to `top`.
- `if self.top is None: return "Stack Empty"`: prevents `AttributeError` on empty stack underflow.
- `data = self.top.data`: saves the top value before unlinking (added during `reverse_string` at `[05:28:39 | t=19719]`).
- `self.top = self.top.next`: removes top node in `O(1)`.
- `is_empty`: returns `True` when `self.top` is `None`.
- `peek`: returns top value without moving `self.top`.

```python
    def traverse(self):
        temp = self.top
        while temp is not None:
            print(temp.data, end=" ")
            temp = temp.next

    def size(self):
        temp = self.top
        counter = 0
        while temp is not None:
            temp = temp.next
            counter += 1
        return counter
```
- `traverse`: walks from `self.top` down to `None` using `temp`.
- `size`: counts nodes by traversing from `self.top` to `None`.

#### Chunk 3: Fixed-Size Array `Stack` (`04_stack_array.py`)
```python
class Stack:
    def __init__(self, size):
        self.size = size
        self.stack = [None] * self.size
        self.top = -1

    def push(self, value):
        if self.top == self.size - 1:
            return "Overflow"
        else:
            self.top += 1
            self.stack[self.top] = value

    def pop(self):
        if self.top == -1:
            return "Empty"
        else:
            data = self.stack[self.top]
            self.top -= 1
            print(data)

    def traverse(self):
        for i in range(self.top + 1):
            print(self.stack[i], end=" ")
```
- `self.stack = [None] * self.size`: pre-allocates fixed slots (fixed from repo's `self.__stack` mismatch).
- `self.top = -1`: indicates no elements are currently in the stack.
- `self.top == self.size - 1`: checks full capacity before incrementing `top`.
- `self.top += 1; self.stack[self.top] = value`: moves `top` forward, then writes.
- `self.top == -1` in `pop`: checks underflow.
- `self.top -= 1; print(data)`: shrinks active boundary; does not erase underlying array slot.
- `range(self.top + 1)`: prints only active slots `0` through `top`, ignoring stale slots above `top`.

#### Chunk 4: `reverse_string` and `text_editor` (`03_stack_linked_list.py`)
```python
def reverse_string(string):
    s = Stack()
    for i in string:
        s.push(i)
    res = ""
    while not s.is_empty():
        res = res + s.pop()
    print(res)
```
- Pushes every character (`O(n)`), then pops into `res` (`O(n)`).
- Time: `O(n)`. Space: `O(n)` (video notes this wastes memory compared to in-place swapping).

```python
def text_editor(text, pattern):
    u = Stack()
    r = Stack()
    for i in text:
        u.push(i)
    for i in pattern:
        if i == "u":
            data = u.pop()
            r.push(data)
        else:
            data = r.pop()
            u.push(data)
    res = ""
    while not u.is_empty():
        res = u.pop() + res
    print(res)
```
- Loads initial characters into undo stack `u`.
- On `'u'`: pops top char from `u` and pushes it onto redo stack `r`.
- On `'r'` (`else`): pops from `r` and pushes back onto `u`.
- `res = u.pop() + res`: prepends each popped char so the final string reads forward, not reversed.

#### Chunk 5: `celebrity(L)` (`03_stack_linked_list.py`)
```python
def celebrity(L):
    s = Stack()
    for i in range(len(L)):
        s.push(i)
    while s.size() >= 2:
        i = s.pop()
        j = s.pop()
        if L[i][j] == 0:
            s.push(i)
        else:
            s.push(j)
    cel = s.pop()
    for i in range(len(L)):
        if i != cel:
            if L[i][cel] != 1 or L[cel][i] != 0:
                print("No celebrity")
                return
    print("Celebrity is", cel)
```
- Pushes all person indices `0..n-1` onto `s`.
- Pops two people `i` and `j`:
  - If `L[i][j] == 0` (`i` does not know `j`), `j` cannot be celebrity -> push `i` back.
  - Else (`i` knows `j`), `i` cannot be celebrity -> push `j` back.
- Last person `cel = s.pop()` is the sole candidate.
- Final loop verifies everyone else knows `cel` (`L[i][cel] == 1`) and `cel` knows no one (`L[cel][i] == 0`).

#### Chunk 6: Balanced Brackets (`brackets` and `check_balanced_parenthesis`)
```python
def check_balanced_parenthesis(s):
    stk = Stack()
    for item in s:
        if item == "(":
            stk.push(item)
        elif item == "{":
            stk.push(item)
        elif item == "[":
            stk.push(item)
        elif item == ")":
            if stk.peek() == "(":
                stk.pop()
            else:
                return False
        elif item == "}":
            if stk.peek() == "{":
                stk.pop()
            else:
                return False
        elif item == "]":
            if stk.peek() == "[":
                stk.pop()
            else:
                return False
        else:
            continue
    return stk.is_empty()
```
- Pushes opening brackets `(`, `{`, `[`.
- Ignores operands/operators (`else: continue`).
- On closing bracket, verifies `stk.peek()` matches the corresponding opening bracket; if matched, pops; else returns `False`.
- Returns `stk.is_empty()` so leftover unclosed opening brackets return `False`.

---

### 6. Stack Trace Tables

#### Trace 1: `text_editor("Hello", "uurruuuur")`
Initial `u` (bottom -> top): `['H', 'e', 'l', 'l', 'o']`, `r`: `[]`.

| Step | Op | `u` (bottom -> top) | `r` (bottom -> top) | Action |
| :--- | :--- | :--- | :--- | :--- |
| 0 | init | `H, e, l, l, o` | `(empty)` | Push `"Hello"` to `u` |
| 1 | `'u'` | `H, e, l, l` | `o` | Pop `'o'` from `u`, push to `r` |
| 2 | `'u'` | `H, e, l` | `o, l` | Pop `'l'` from `u`, push to `r` |
| 3 | `'r'` | `H, e, l, l` | `o` | Pop `'l'` from `r`, push to `u` |
| 4 | `'r'` | `H, e, l, l, o` | `(empty)` | Pop `'o'` from `r`, push to `u` |
| 5 | `'u'` | `H, e, l, l` | `o` | Pop `'o'` from `u`, push to `r` |
| 6 | `'u'` | `H, e, l` | `o, l` | Pop `'l'` from `u`, push to `r` |
| 7 | `'u'` | `H, e` | `o, l, l` | Pop `'l'` from `u`, push to `r` |
| 8 | `'u'` | `H` | `o, l, l, e` | Pop `'e'` from `u`, push to `r` |
| 9 | `'r'` | `H, e` | `o, l, l` | Pop `'e'` from `r`, push to `u` |

Final rebuild loop (`res = u.pop() + res`): pops `'e'` (`"e"`), then `'H'` (`"He"`). Output: `He`.

#### Trace 2: `celebrity(L)` on `L_cel_2`
Matrix `L_cel_2`: `0->2`, `1->2`, `3->2`; `2` knows nobody (`[0,0,0,0]`).

| Step | Stack `s` (top at right) | Popped `i, j` | Check `L[i][j]` | Eliminated | Pushed Back |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Init | `[0, 1, 2, 3]` | - | - | - | - |
| 1 | `[0, 1]` | `i=3, j=2` | `L[3][2] == 1` | `3` (knows `2`) | `2` |
| 2 | `[0, 1, 2]` -> `[0]` | `i=2, j=1` | `L[2][1] == 0` | `1` (unknown by `2`) | `2` |
| 3 | `[0, 2]` -> `[]` | `i=2, j=0` | `L[2][0] == 0` | `0` (unknown by `2`) | `2` |
| Final | `[2]` | `cel = 2` | Verify `i=0,1,3`: `L[i][2]==1` and `L[2][i]==0` | - | Output: `Celebrity is 2` |

*(For `L_no_cel` in `stacks_using_linkedlists.md` Cell 9, elimination yields candidate `2`, and verification fails at `i=0` because `L[0][2] == 0`, printing `No celebrity`.)*

---

### 7. Stack Common Bugs (General + Original Repo)
1. **Repo bug (`stacks_using_arrays.md`):** `__init__` defines `self.__stack = [None] * self.size`, while `push`, `pop`, `traverse` use `self.stack`. Raises `AttributeError` when run verbatim.
2. **Repo bug (`stacks_using_arrays.md`):** `pop()` prints `data` and returns `None` instead of returning `data`, while empty check returns `"Empty"`.
3. **Repo bug (`stacks_using_linkedlists.md`):** `text_editor` does not check `is_empty()` before `pop()`. An extra `'u'` or `'r'` pushes the string `"Stack Empty"` onto the opposite stack. Also treats any character other than `'u'` as `'r'`.
4. **Repo bug (`stacks_using_linkedlists.md`):** `celebrity(L)` calls `s.size()` inside `while s.size() >= 2`. Because `Stack.size()` traverses the linked list in `O(n)`, the loop becomes `O(n^2)` instead of `O(n)`.
5. **Repo bug (`queue_LL_implemetation.md`):** `check_balanced_parenthesis` was pasted into the Queue notebook where `Stack` is not defined (`NameError`), while `stacks_using_linkedlists.md` only had `brackets()` for `()` only.
6. **General pitfall:** Calling `print(self.stack)` in an array stack shows stale popped items because `pop()` only decrements `top`. Always print `0..top`.
7. **General pitfall:** In `text_editor`, writing `res = res + u.pop()` reverses the final text; use `res = u.pop() + res`.

---

### 8. Stack Rebuild-from-Memory Blanked Code + Answers

#### Blanked Code (Linked List `Stack` + Fixed Array `Stack`)
```python
class StackLL:
    def __init__(self):
        self.top = _____(1)_____

    def push(self, value):
        new_node = Node(value)
        new_node.next = _____(2)_____
        self.top = _____(3)_____

    def pop(self):
        if self.top is None:
            return "Stack Empty"
        data = self.top.data
        self.top = _____(4)_____
        return data

class StackArray:
    def __init__(self, size):
        self.size = size
        self.stack = [None] * size
        self.top = _____(5)_____

    def push(self, value):
        if self.top == _____(6)_____:
            return "Overflow"
        self.top += 1
        _____(7)_____ = value
```

**Answers:**
1. `None`
2. `self.top`
3. `new_node`
4. `self.top.next`
5. `-1`
6. `self.size - 1`
7. `self.stack[self.top]`

---

### 9. Stack One-Line C++ Comparison
> **Added by AI, not from the video:** In C++, `std::stack<T>` wraps `std::deque<T>` by default (`push`, `pop`, `top`, `empty`, `size` in `O(1)`), and note that `pop()` returns `void` so you must read `top()` before `pop()`.

---

## Part B: Queue

### 1. Definition & When to Use
A **Queue** is a linear data structure that follows **FIFO (First In, First Out)**: the first item inserted is the first item removed.
Insertion (`enqueue`) happens at `rear` (tail), and deletion (`dequeue`) happens at `front` (head), like people standing in a movie ticket line.

**When to use:**
- Serving requests in arrival order (ticket counters, print queues, task scheduling).
- Buffering data streams where oldest data must be processed first.
- Level-order / breadth-first traversal (Added by AI, not from the video).

---

### 2. Diagram Spec: Base Structure

```text
  front                                      rear
    |                                          |
    v                                          v
  [ 3 | next ] -> [ 4 | next ] -> [ 5 | next ] -> [ 7 | None ]
  (dequeue here)                               (enqueue here)
```

Empty Queue: `self.front = None`, `self.rear = None`.
Single-item Queue: `self.front` and `self.rear` both point to the same `Node`.

---

### 3. Diagram Spec: `enqueue` and `dequeue`

**`enqueue(8)` at `rear` (`O(1)`):**
```text
Before: front -> [3] -> [4] -> [5] -> [7] <- rear
Step 1: new_node = Node(8)
Step 2: rear.next = new_node       ([7] -> [8])
Step 3: rear = new_node            (rear moves to [8])
After:  front -> [3] -> [4] -> [5] -> [7] -> [8] <- rear
```
*(Special case: if `self.front == None`, set both `self.front = new_node` and `self.rear = new_node`.)*

**`dequeue()` at `front` (`O(1)`):**
```text
Before: front -> [3] -> [4] -> [5] -> [7] <- rear
Step 1: self.front = self.front.next
After:  front -> [4] -> [5] -> [7] <- rear
```

---

### 4. Queue Operations Complexity Table

| Operation | Queue (LL with `front` + `rear`) | Queue (LL with `front` only) | Queue Using 2 Stacks (`a`, `b`) |
| :--- | :--- | :--- | :--- |
| `enqueue(value)` | `O(1)` | `O(n)` (must traverse to tail) | `O(1)` (`a.push(value)`) |
| `dequeue()` | `O(1)` | `O(1)` (at `front`) | `O(n)` worst-case, `O(1)` amortized (Added by AI, not from the video) |
| `is_empty()` | `O(1)` | `O(1)` | `O(1)` (`a.is_empty() and b.is_empty()`) |
| `front_item()` | `O(1)` | `O(1)` | `O(1)` if `b` non-empty, `O(n)` if transfer needed (Added by AI, not from the video) |
| `rear_item()` | `O(1)` | `O(n)` | Not implemented in repo |
| `traverse()` | `O(n)` | `O(n)` | Not implemented in repo |

---

### 5. Queue Code in Small Chunks (Line-by-Line)

#### Chunk 1: `Queue` Linked List Implementation (`05_queue_linked_list.py`)
```python
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.front == None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
```
- `self.front = None; self.rear = None`: empty queue has neither front nor rear.
- `if self.front == None`: first node becomes both `front` and `rear`.
- `self.rear.next = new_node; self.rear = new_node`: appends after tail and updates `rear` in `O(1)`.

```python
    def dequeue(self):
        if self.front == None:
            return "Queue empty"
        else:
            self.front = self.front.next

    def is_empty(self):
        return self.front == None

    def front_item(self):
        if not self.is_empty():
            return self.front.data
        else:
            return "Empty queue"

    def rear_item(self):
        if not self.is_empty():
            return self.rear.data
        else:
            return "Empty queue"

    def traverse(self):
        temp = self.front
        while temp is not None:
            print(temp.data, end=" ")
            temp = temp.next
```
- `dequeue`: checks empty queue, otherwise advances `self.front` to `self.front.next`.
- `is_empty`: checks `self.front == None`.
- `front_item` / `rear_item`: safely reads `.data` only when queue is non-empty.
- `traverse`: loops `temp` from `self.front` until `None`.

#### Chunk 2: Queue Using 2 Stacks (`stacks_using_linkedlists.md` Cells 15-16)
```python
a = Stack()
b = Stack()

def enqueue_stack(value):
    a.push(value)

def dequeue_stack():
    if not b.is_empty():
        b.pop()
    else:
        if a.is_empty():
            print("Empty queue")
        else:
            while not a.is_empty():
                data = a.pop()
                b.push(data)
            b.pop()
```
- `a`: input stack holding newly enqueued items (newest on top).
- `b`: output stack holding reversed items (oldest on top).
- `enqueue_stack(value)`: pushes directly onto `a`.
- `dequeue_stack()`:
  - If `b` is not empty, pops from `b` (oldest item).
  - If `b` is empty and `a` is also empty, prints `"Empty queue"`.
  - Otherwise transfers all items from `a` into `b` (reversing LIFO to FIFO), then pops from `b`.

---

### 6. Queue Trace Table (`Queue` LL)

Operations: `enqueue(3)`, `enqueue(4)`, `enqueue(5)`, `enqueue(7)`, `dequeue()`, `enqueue(8)`, `dequeue()`.

| Step | Operation | `front.data` | `rear.data` | Queue (`front -> rear`) |
| :--- | :--- | :--- | :--- | :--- |
| 0 | `Queue()` | `None` | `None` | `(empty)` |
| 1 | `enqueue(3)` | `3` | `3` | `3` |
| 2 | `enqueue(4)` | `3` | `4` | `3 -> 4` |
| 3 | `enqueue(5)` | `3` | `5` | `3 -> 4 -> 5` |
| 4 | `enqueue(7)` | `3` | `7` | `3 -> 4 -> 5 -> 7` |
| 5 | `dequeue()` | `4` | `7` | `4 -> 5 -> 7` |
| 6 | `enqueue(8)` | `4` | `8` | `4 -> 5 -> 7 -> 8` |
| 7 | `dequeue()` | `5` | `8` | `5 -> 7 -> 8` |

---

### 7. Queue Common Bugs (General + Original Repo)
1. **Repo bug (`queue_LL_implemetation.md`):** `dequeue()` never resets `self.rear = None` when the last element is removed (`self.front` becomes `None`, while `self.rear` stays dangling on the old node). Confirmed in script output: `dangling q.rear.data: 8` when `is_empty()` is `True`.
2. **Repo bug (`queue_LL_implemetation.md`):** `dequeue()` does not return the removed item's value (returns `None` on non-empty queue, `"Queue empty"` on empty queue).
3. **Repo bug (`stacks_using_linkedlists.md`):** `dequeue_stack()` calls `b.pop()` without `return`, so it discards the popped item and returns `None`.
4. **Repo bug (`stacks_using_linkedlists.md`):** `a` and `b` are global `Stack()` instances instead of a `QueueUsingStacks` class, so you cannot instantiate two independent queues.
5. **Repo bug (`queue_LL_implemetation.md`):** Cell 12 defines `check_balanced_parenthesis` using `Stack()` inside the Queue notebook where `Stack` is not imported or defined.
6. **General pitfall:** Using only a `front` pointer in a linked-list queue degrades `enqueue` from `O(1)` to `O(n)`.

---

### 8. Queue Rebuild-from-Memory Blanked Code + Answers

#### Blanked Code
```python
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.front == None:
            self.front = _____(1)_____
            self.rear = _____(2)_____
        else:
            _____(3)_____ = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front == None:
            return "Queue empty"
        self.front = _____(4)_____
        if self.front is None:
            self.rear = _____(5)_____

def dequeue_stack(a, b):
    if not b.is_empty():
        return b.pop()
    if a.is_empty():
        return "Empty queue"
    while not a.is_empty():
        _____(6)_____
    return _____(7)_____
```

**Answers:**
1. `new_node`
2. `new_node`
3. `self.rear.next`
4. `self.front.next`
5. `None` (fixes dangling `rear` bug)
6. `b.push(a.pop())`
7. `b.pop()`

---

### 9. Queue One-Line C++ Comparison
> **Added by AI, not from the video:** In C++, `std::queue<T>` wraps `std::deque<T>` (`push` at back, `pop` from front in `O(1)`), and exposes `front()` and `back()` with `pop()` returning `void`.

---

## Queue Using 2 Stacks: Logic Summary
- Stack `a` receives all `enqueue` calls (`O(1)`).
- Stack `b` serves all `dequeue` calls.
- Because pushing onto `a` reverses arrival order (newest on top), popping everything from `a` and pushing onto `b` reverses it a second time, placing the oldest item on top of `b`.
- Only transfer `a -> b` when `b` becomes empty, so items already in `b` maintain correct FIFO order ahead of newer items arriving in `a`.
- *(Note: The spoken walkthrough of this topic falls after `[06:25:53 | t=23153]` and is missing from `ch4_stack_queue.txt`.)*

---

## Recursion MCQs from Transcript
- **Status: Not available in the provided files.**
- `ch4_stack_queue.txt` ends at `[06:25:53 | t=23153]` right as the instructor starts typing `Queue` using Linked List (`self.data = value; self.next = ...`).
- None of the 4 allowed input files (`ch4_stack_queue.txt`, `stacks_using_arrays.md`, `stacks_using_linkedlists.md`, `queue_LL_implemetation.md`) contain the `06:25:53` - `06:46:14` transcript segment or any Recursion MCQs.

---

## Glossary
- **LIFO (Last In, First Out):** Removal rule where the most recently added item is removed first (Stack).
- **FIFO (First In, First Out):** Removal rule where the earliest added item is removed first (Queue).
- **`top`:** Pointer or index tracking the active top element of a Stack (`None` for empty LL, `-1` for empty array).
- **`front`:** Pointer to the head of a Queue where `dequeue` removes elements.
- **`rear`:** Pointer to the tail of a Queue where `enqueue` adds elements.
- **`push` / `pop`:** Stack operations to insert onto `top` and remove from `top`.
- **`peek`:** Stack operation to read `top` without removing it.
- **`enqueue` / `dequeue`:** Queue operations to insert at `rear` and remove from `front`.
- **Overflow / Underflow:** Attempting to `push` into a full fixed-size stack (`top == size - 1`), or `pop`/`dequeue` from an empty structure.
- **Celebrity Problem:** Finding the unique person `cel` in an `n x n` knows-matrix where everyone knows `cel` (`L[i][cel] == 1`) and `cel` knows nobody (`L[cel][i] == 0`).

---

## Self-Test Questions (With Answers)

1. **Q:** Why does the video's `celebrity(L)` implementation take `O(n^2)` time in Python even though the algorithm is `O(n)`?
   **A:** The `while s.size() >= 2:` loop calls `Stack.size()` on every iteration, and `Stack.size()` traverses the entire linked list (`O(n)`), making `n - 1` iterations cost `O(n^2)`. Caching a `self.count` attribute makes `size()` `O(1)`.

2. **Q:** In the fixed-size array stack (`04_stack_array.py`), why is `print(s.stack)` wrong after calling `s.pop()`?
   **A:** `pop()` only decrements `self.top` and leaves the old values inside the Python list slots above `top`. You must traverse `range(self.top + 1)`.

3. **Q:** In Queue using 2 stacks (`a` for enqueue, `b` for dequeue), what happens if you transfer `a -> b` while `b` is still non-empty?
   **A:** Newer items from `a` would get pushed on top of older items in `b`, breaking FIFO order. Only transfer when `b.is_empty()` is `True`.

---

## VERIFY THIS List
1. **Missing transcript segment (`06:25:53` - `06:46:14`):** Verify the video/captions after `[06:25:53 | t=23153]` for the spoken Queue Linked List explanation, Queue using 2 stacks explanation, and the Recursion MCQs (not present in `ch4_stack_queue.txt`).
2. **Repo bug in `stacks_using_arrays.md`:** `self.__stack` vs `self.stack` attribute mismatch causes `AttributeError` unless unified (`04_stack_array.py` fixes this to `self.stack`).
3. **Repo bug in `stacks_using_arrays.md`:** `pop()` prints `data` and returns `None` instead of returning `data`.
4. **Repo bug in `queue_LL_implemetation.md`:** `Queue.dequeue()` does not return dequeued data and leaves `self.rear` dangling when the queue becomes empty (`dangling q.rear.data: 8` observed in test run).
5. **Repo bug in `queue_LL_implemetation.md`:** `check_balanced_parenthesis` (Cell 12) calls `Stack()` without `Stack` being defined in that notebook; moved to `03_stack_linked_list.py`.
6. **Repo bug in `stacks_using_linkedlists.md`:** `dequeue_stack()` lacks `return` before `b.pop()` (returns `None` instead of dequeued value), and `a`/`b` are global variables.
7. **Repo bug in `stacks_using_linkedlists.md`:** `text_editor` pushes `"Stack Empty"` if `'u'` or `'r'` is called on an empty stack; `celebrity(L)` calls `O(n)` `s.size()` inside the `while` loop.
8. **Notebook cell state mismatch:** `stacks_using_linkedlists.md` Cell 9 defines `L` with `L[0][3] = 0`, whereas Cell 13 prints `L[0][3] = 1` (modified in-memory during recording).


---

## Queue Walkthrough & Recursion MCQ Supplement (06:25:53 - 06:46:14)

This supplement fills the `06:25:53` to `06:46:14` transcript segment that fell across the initial split boundary (read directly from `gap_queue.txt`).

- `[06:25:53 | t=23153]` **Queue using Linked List walkthrough**: Constructor sets `self.front = None` and `self.rear = None`. On `enqueue(value)` into an empty queue, both `front` and `rear` point to the new node. On a non-empty queue, link `self.rear.next = new_node` and move `self.rear = new_node`.
- `[06:31:22 | t=23482]` **Dequeue walkthrough**: Check if `self.front == None` (`Empty`). Otherwise advance `self.front = self.front.next` so the old front disconnects automatically.
- `[06:38:40 | t=23920]` **Queue using 2 Stacks (interview problem)**: Use `S1` for enqueue (push every new element onto `S1`). On dequeue, if `S2` is empty, pop every item from `S1` and push onto `S2` (reversing order into FIFO), then pop from `S2`. Example traced: enqueue 2, 3, 4, 5 -> transfer to `S2` (top is 2) -> dequeue 2 -> enqueue 7 onto `S1` -> dequeue 3, 4, 5 from `S2` -> enqueue 8 -> `S2` is empty so transfer 7, 8 to `S2`.
- `[06:43:23 | t=24203]` **Recursion MCQ with Queue**: Traces a recursive function on `n = 123` that enqueues `n % 10` (`3`, then `2`, then `1`) before recursing on `n // 10` down to base case `n == 0` returning `0`. Unwinding computes `res * 10 + q.dequeue()`: `0*10 + 3 = 3`, `3*10 + 2 = 32`, `32*10 + 1 = 321` (reverses the digits of `123` to `321`).


---

# Video 2, Part 4: Hashing (06:46:14 - 09:24:04)

Source: CampusX DSA using Python by Nitish Singh (`f9Aje_cN_CY`)
Code extracted to:
- `c:\Users\Nidhi\Downloads\python\code\video2\06_hashing_linear_probing.py`
- `c:\Users\Nidhi\Downloads\python\code\video2\07_hashing_chaining.py`

---

## 1. Definition & When to Use

Hashing maps a key through a hash function to an array index so search, insert, and update run in constant `O(1)` average time.
Use hashing whenever you need fast key-value lookups (like Python `dict`): choose **Chaining** when table size must grow dynamically via rehashing, and **Linear Probing** only for fixed-capacity tables where keys do not exceed slots.

---

## 2. Section Timestamps & Transcript Breakdown

### `[06:46:12 | t=24372]` Why Hashing? Fast `O(1)` Search vs Linear Search & Direct Indexing
- Linear search checks items one by one in `O(n)` time (doubling the array doubles search time).
- Array indexing `base_address + index * element_size` takes `O(1)` time regardless of list length.
- Direct-address indexing (storing value `x` at index `x`) gives `O(1)` search, but storing `[0, 1, 3, 10000]` wastes huge memory.

### `[06:55:05 | t=24905]` Hash Functions & Collisions
- A **hash function** maps any key into a valid table index, such as `key % size` for integers or `(sum of ASCII values) % size` for strings.
- `[07:02:36 | t=25356]` A **collision** occurs when two distinct keys produce the same hash index (e.g., `"rat"` and `"dog"` both hashing to `2`).

### `[07:04:52 | t=25492]` Collision Resolution: Closed Addressing vs Open Addressing
- **Closed Addressing (Chaining)**: Store colliding keys at the same hashed index using a linked list of nodes (`Node(key, value, next)`).
- **Open Addressing**: Keep all keys inside the main array; when a slot is occupied, probe forward for the next empty slot.
- Open addressing requires array size to be strictly larger than the number of stored items.

### `[07:06:15 | t=25575]` Chaining, Load Factor, Rehashing & Balanced Trees
- Each cell in the array holds a linked list (`LL`), called a **bucket** (`[08:28:59 | t=30539]`).
- If too many keys collide into one bucket, lookup degrades from `O(1)` toward `O(n)`.
- `[07:13:02 | t=25982]` **Load Factor** ($\lambda = \text{size} / \text{capacity}$) measures how full the table is. When it reaches a threshold (e.g., `2`), **rehashing** doubles capacity and re-inserts every existing item using the new modulo base.
- `[07:16:40 | t=26200]` Alternate approach (used internally in Java's hash table): convert long chains into a balanced tree so worst-case search improves from `O(n)` to `O(log n)`.

### `[07:18:15 | t=26295]` Open Addressing: Linear Probing & Clustering
- Formula: `H(i, i') = (h(i) + k(i')) % size`, where `h(i) = i % size` and `k(i') = i'` (identity function, starting at `i' = 0`).
- On collision, increment `i'` (`1, 2, 3, ...`) and check the next slot sequentially until an empty slot is found.
- **Search in Linear Probing** (`[07:25:54 | t=26754]`): Probe from the home index until either the key matches, a `None` slot is hit (key absent), or probing wraps back to the start index (table full, key absent).
- **Clustering drawback** (`[07:27:45 | t=26865]`): Linear probing forms contiguous blocks of filled items separated by empty gaps, slowing down probes.

### `[07:28:35 | t=26915]` Quadratic Probing
- Formula: `H(i, i') = (h(i) + k(i')) % size`, where `k(i') = i'^2` (`0, 1, 4, 9, ...`).
- Spreads colliding keys farther apart (`+1`, `+4`, `+9`) to reduce primary clustering.
- Note: The instructor mentions coding quadratic probing later (`[07:33:07 | t=27187]`), but the repo only contains linear probing and chaining.

### `[07:33:27 | t=27207]` Coding `Dictionary` with Linear Probing
- Uses two parallel Python lists of fixed `size`: `self.slots` (keys) and `self.data` (values).
- Uses Python's built-in `hash(key)` wrapped with `abs(hash(key)) % self.size` so negative hashes become valid indices and only immutable/hashable keys are accepted.
- Implements `put`, `get`, `rehash`, `hash_function`, `__getitem__`, `__setitem__`, and `__str__`.

### `[08:11:46 | t=29506]` Coding `Dictionary` with Chaining (`Node`, `LL`, `Dictionary`)
- Extends `Node` to store three fields: `key`, `value`, `next`.
- Adapts `LL` methods (`add`, `delete_head`, `remove`, `traverse`, `size`, `search`, `get_node_at_index`) to compare on `key`.
- `make_array` builds `self.buckets` with a loop `[LL() for ...]` instead of `[LL()] * capacity`, because `*` repeats the same `LL` object reference across every bucket (`[08:24:57 | t=30297]`).

### `[08:46:59 | t=31619]` Load Factor & Rehashing in Chaining
- Tracks `self.size` (total stored nodes) vs `self.capacity` (number of buckets).
- On each new key insert, computes `load_factor = self.size / self.capacity`. If `load_factor >= 2`, calls `rehash()` to double `capacity`, allocate fresh buckets, reset `size = 0`, and re-`put` all old nodes.

### `[09:07:46 | t=32866]` Lookup, Deletion, Traversal & Length in Chaining
- Adds `get` / `__getitem__`, `__delitem__` (delegating to `LL.remove`), `__str__` (calling `LL.traverse`), and `__len__` (returning `self.size`).

---

## 3. Diagram Specs (Slots & Collision Handling)

### A. Linear Probing (`size = 5`, keys `36, 41, 22, 37, 51`, `h(k) = k % 5`)
```text
Index:     0      1      2      3      4
        +------+------+------+------+------+
slots:  |  51  |  36  |  41  |  22  |  37  |
        +------+------+------+------+------+
data:   | 'e'  | 'a'  | 'b'  | 'c'  | 'd'  |
        +------+------+------+------+------+
Probes:
  36 -> idx 1 (free)
  41 -> idx 1 (hit 36) -> probe idx 2 (free)
  22 -> idx 2 (hit 41) -> probe idx 3 (free)
  37 -> idx 2 (hit 41) -> 3 (hit 22) -> probe idx 4 (free)
  51 -> idx 1 -> 2 -> 3 -> 4 -> wrap (4+1)%5 = 0 (free)
```

### B. Chaining + Rehashing (`capacity = 5` -> `capacity = 10` / `8`)
```text
buckets (array of LL objects, size = 5):
  [0] -> None
  [1] -> [47|v1] -> [16|v2] -> [21|v3] -> [31|v4] -> None   (all k % 5 == 1)
  [2] -> None
  [3] -> None
  [4] -> None

When load_factor = size / capacity >= 2:
  1. Allocate new buckets of size 2 * capacity.
  2. Reset size = 0.
  3. Recompute abs(hash(key)) % new_capacity for every node and insert into new buckets.
```

---

## 4. Operations Complexity Table

| Operation | Linear Probing (Avg) | Linear Probing (Worst) | Chaining (Avg) | Chaining (Worst) | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Search (`get`) | `O(1)` | `O(n)` *(Added by AI, not from the video)* | `O(1)` | `O(n)` (`O(log n)` with balanced tree) | Video states `O(1)` avg and `O(n)` for long chains; tree `O(log n)` at `t=26239` |
| Insert / Update (`put`) | `O(1)` | `O(n)` *(Added by AI, not from the video)* | `O(1)` (amortized with rehash) *(Added by AI, not from the video)* | `O(n)` (during `rehash` or long chain) *(Added by AI, not from the video)* | Chaining `LL.add` appends at tail in `O(chain_len)` |
| Delete (`__delitem__`) | Not implemented | Not implemented | `O(1)` *(Added by AI, not from the video)* | `O(n)` *(Added by AI, not from the video)* | Naive `None` in linear probing breaks probe chains |
| Traverse (`__str__`) | `O(size)` *(Added by AI, not from the video)* | `O(size)` *(Added by AI, not from the video)* | `O(capacity + size)` *(Added by AI, not from the video)* | `O(capacity + size)` *(Added by AI, not from the video)* | Visits every slot/bucket |

---

## 5. Code Chunks & Line-by-Line Explanations

### Part A: Linear Probing (`06_hashing_linear_probing.py`)

#### Chunk 1: Initialization & Hash Helpers
```python
class Dictionary:
  def __init__(self, size):
    self.size = size
    self.slots = [None] * self.size
    self.data = [None] * self.size

  def rehash(self, old_hash):
    return (old_hash + 1) % self.size

  def hash_function(self, key):
    return abs(hash(key)) % self.size
```
- `self.size = size`: Stores fixed table capacity.
- `self.slots = [None] * self.size`: Parallel array holding keys (`None` marks empty).
- `self.data = [None] * self.size`: Parallel array holding values at matching indices.
- `rehash`: Advances one slot linearly and wraps around using `% self.size`.
- `hash_function`: Calls Python `hash(key)`, forces non-negative with `abs()`, and fits within `[0, size - 1]`.

#### Chunk 2: `put(self, key, value)`
```python
  def put(self, key, value):
    hash_value = self.hash_function(key)

    if self.slots[hash_value] == None:
      self.slots[hash_value] = key
      self.data[hash_value] = value
    else:
      if self.slots[hash_value] == key:
        self.data[hash_value] = value
      else:
        new_hash_value = self.rehash(hash_value)

        while self.slots[new_hash_value] != None and self.slots[new_hash_value] != key:
          new_hash_value = self.rehash(new_hash_value)

        if self.slots[new_hash_value] == None:
          self.slots[new_hash_value] = key
          self.data[new_hash_value] = value
        else:
          self.data[new_hash_value] = value
```
- Computes home index `hash_value`.
- If home slot is `None`, writes both `key` and `value`.
- Otherwise, if home slot already holds `key`, updates `self.data[hash_value]`.
- Otherwise, probes forward via `rehash` while slots are occupied by *other* keys (`!= None` and `!= key`).
- On loop exit, inserts into `None` slot or updates matching `key` slot. (Warning: loops forever if table is full and `key` is new.)

#### Chunk 3: `get(self, key)` & Magic Methods
```python
  def get(self, key):
    start_position = self.hash_function(key)
    current_position = start_position

    while self.slots[current_position] != None:
      if self.slots[current_position] == key:
        return self.data[current_position]

      current_position = self.rehash(current_position)

      if current_position == start_position:
        return "Not Found"

    return "None wala Not Found"

  def __str__(self):
    for i in range(len(self.slots)):
      if self.slots[i] != None:
        print(self.slots[i], ":", self.data[i], end=' ')
    return ""

  def __getitem__(self, key):
    return self.get(key)

  def __setitem__(self, key, value):
    self.put(key, value)
```
- Saves `start_position` so a full-circle scan stops instead of looping infinitely.
- Loops while `slots[current_position]` is not `None`. If `key` matches, returns its value.
- Advances `current_position`; if back at `start_position`, returns `"Not Found"`.
- Exiting the `while` loop means a `None` gap was reached, returning `"None wala Not Found"`.
- `__getitem__` and `__setitem__` enable `D[key]` and `D[key] = value`.
- `__str__` prints each non-empty pair and returns `""`.

---

### Part B: Chaining (`07_hashing_chaining.py`)

#### Chunk 1: `Node` and `LL` Bucket List
```python
class Node:
  def __init__(self, key, value):
    self.key = key
    self.value = value
    self.next = None
```
- Stores both `key` and `value` inside each linked-list node, plus `next`.

```python
class LL:
  def __init__(self):
    self.head = None

  def add(self, key, value):
    new_node = Node(key, value)
    if self.head == None:
      self.head = new_node
    else:
      temp = self.head
      while temp.next != None:
        temp = temp.next
      temp.next = new_node

  def delete_head(self):
    if self.head == None:
      return "Empty"
    else:
      self.head = self.head.next

  def remove(self, key):
    if self.head.key == key:
      self.delete_head()
      return
    if self.head == None:
      return "Empty"
    else:
      temp = self.head
      while temp.next != None:
        if temp.next.key == key:
          break
        temp = temp.next
      if temp.next == None:
        return "Not Found"
      else:
        temp.next = temp.next.next
```
- `add`: Appends `Node(key, value)` to the tail of the bucket chain.
- `delete_head`: Advances `self.head` to `self.head.next`.
- `remove`: Checks `self.head.key == key` first (bug if `self.head` is `None`!), otherwise walks until `temp.next.key == key` and unlinks that node.
- Helper methods `traverse`, `size`, `search` (returns `0`-based position or `-1`), and `get_node_at_index` operate on `key` / `value`.

#### Chunk 2: `Dictionary` Setup, `make_array`, and `hash_function`
```python
class Dictionary:
  def __init__(self, capacity):
    self.capacity = capacity
    self.size = 0
    self.buckets = self.make_array(self.capacity)

  def make_array(self, capacity):
    L = []
    for i in range(capacity):
      L.append(LL())
    return L

  def hash_function(self, key):
    return abs(hash(key)) % self.capacity
```
- `self.capacity`: Number of `LL` buckets.
- `self.size`: Count of stored key-value pairs (needed for load factor and `len()`).
- `make_array`: Creates `capacity` separate `LL()` instances.

#### Chunk 3: `put`, `get_node_index`, and `rehash`
```python
  def put(self, key, value):
    bucket_index = self.hash_function(key)
    node_index = self.get_node_index(bucket_index, key)

    if node_index == -1:
      self.buckets[bucket_index].add(key, value)
      self.size += 1
      load_factor = self.size / self.capacity
      print(load_factor)
      if (load_factor >= 2):
        self.rehash()
    else:
      node = self.buckets[bucket_index].get_node_at_index(node_index)
      node.value = value

  def rehash(self):
    self.capacity = self.capacity * 2
    old_buckets = self.buckets
    self.size = 0
    self.buckets = self.make_array(self.capacity)

    for i in old_buckets:
      for j in range(i.size()):
        node = i.get_node_at_index(j)
        key_item = node.key
        value_item = node.value
        self.put(key_item, value_item)
```
- `put`: Finds `bucket_index`, searches bucket for `key`.
- If `node_index == -1` (new key): appends node, increments `self.size`, prints `load_factor`, and triggers `rehash()` if `load_factor >= 2`.
- Else (existing key): fetches node at `node_index` and overwrites `node.value`.
- `rehash`: Doubles `self.capacity`, saves `old_buckets`, resets `self.size = 0`, allocates new empty `LL` buckets, and calls `self.put` for every `(key, value)` in every old bucket.

#### Chunk 4: `get`, `__delitem__`, `__str__`, `__len__`
```python
  def get(self, key):
    bucket_index = self.hash_function(key)
    res = self.buckets[bucket_index].search(key)
    if res == -1:
      return "Not Present"
    else:
      node = self.buckets[bucket_index].get_node_at_index(res)
      return node.value

  def __delitem__(self, key):
    bucket_index = self.hash_function(key)
    self.buckets[bucket_index].remove(key)

  def __str__(self):
    for i in self.buckets:
      i.traverse()
    return ""

  def __len__(self):
    return self.size
```
- `get`: Hashes `key` to `bucket_index`, searches the `LL`, returns `"Not Present"` if `-1`, else `node.value`.
- `__delitem__`: Computes `bucket_index` and calls `remove(key)` (note: forgets to decrement `self.size`).
- `__str__`: Traverses all buckets, printing `key --> value`.
- `__len__`: Returns `self.size`.

---

## 6. Trace Tables (Collisions & Rehashing)

### Trace 1: Linear Probing on Video Keys (`size = 5`, `h(k) = k % 5`)
Keys from `[07:18:46 | t=26326]` and `06_hashing_linear_probing.py` Test 4: `36, 41, 22, 37, 51`.

| Step | Key | `h(k) = k % 5` | Probe Sequence | Action | `slots` After Step |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `36` | `1` | `1` (free) | Insert at `1` | `[None, 36, None, None, None]` |
| 2 | `41` | `1` | `1` (36) -> `2` (free) | Collision; insert at `2` | `[None, 36, 41, None, None]` |
| 3 | `22` | `2` | `2` (41) -> `3` (free) | Collision; insert at `3` | `[None, 36, 41, 22, None]` |
| 4 | `37` | `2` | `2` (41) -> `3` (22) -> `4` (free) | Collision; insert at `4` | `[None, 36, 41, 22, 37]` |
| 5 | `51` | `1` | `1` -> `2` -> `3` -> `4` -> `0` (free) | Wrap around; insert at `0` | `[51, 36, 41, 22, 37]` |

### Trace 2: Chaining + Rehashing on Video Keys (`[07:13:50 | t=26030]`)
Concept trace from video: `37, 42, 67, 22, 57` starting at `capacity = 5` (`h(k) = k % 5`), then rehashed into `capacity = 8` (`h(k) = k % 8`).

| Phase | Key | Bucket (`k % cap`) | Bucket Contents After Insert |
| :--- | :--- | :--- | :--- |
| Before Rehash (`cap=5`) | `37, 42, 67, 22, 57` | All `k % 5 == 2` | Bucket `2`: `37 -> 42 -> 67 -> 22 -> 57` (chain length 5, `load_factor = 1.0`) |
| Rehash (`cap=8`) | `37` | `37 % 8 = 5` | Bucket `5`: `37` |
| Rehash (`cap=8`) | `42` | `42 % 8 = 2` | Bucket `2`: `42` |
| Rehash (`cap=8`) | `67` | `67 % 8 = 3` | Bucket `3`: `67` |
| Rehash (`cap=8`) | `22` | `22 % 8 = 6` | Bucket `6`: `22` |
| Rehash (`cap=8`) | `57` | `57 % 8 = 1` | Bucket `1`: `57` |

*(In `07_hashing_chaining.py`, Test 3 uses `capacity = 2` with `load_factor >= 2` threshold: inserting 4 keys triggers `load_factor = 2.0`, doubling `capacity` to `4` and resetting `load_factor` to `1.0`.)*

---

## 7. Common Bugs & Original Repo Bugs

1. **Mutable keys (`TypeError`)**: Passing a list like `D1[[1, 2, 3]] = "Hello"` raises `TypeError: unhashable type: 'list'` because lists are mutable and unhashable.
2. **Infinite loop on full table (Linear Probing repo bug)**: In `06_hashing_linear_probing.py`, `put()` has no `if new_hash_value == hash_value:` check. Inserting a new key into a full table loops forever.
3. **Load factor too high**: Without rehashing (or with a huge threshold), chains or probe clusters grow long, degrading lookups from `O(1)` toward `O(n)`.
4. **Deleting breaking probe chain (Linear Probing)**: *(Added by AI, not from the video)* Replacing a deleted key with `None` in linear probing breaks `get()` for keys placed later along that probe chain (because `get()` stops on `None`); real open-addressing tables use a sentinel/tombstone marker.
5. **Empty-bucket crash on `del` (Chaining repo bug)**: In `LL.remove(key)`, `if self.head.key == key:` runs *before* `if self.head == None:`, raising `AttributeError: 'NoneType' object has no attribute 'key'` whenever a deleted key hashes to an empty bucket.
6. **`len(D)` wrong after `del` (Chaining repo bug)**: `Dictionary.__delitem__` calls `remove(key)` without decrementing `self.size`, leaving `len(D)` and `load_factor` inflated.
7. **Side effects in `rehash()` and `__str__()` (Repo quirks)**: `rehash()` calls `self.put()`, printing intermediate `load_factor` values; `__str__()` prints directly to stdout and returns `""`.

---

## 8. Rebuild-From-Memory Blanked Code

### Exercise: Fill in the blanks (`____`)

```python
# A. Linear Probing get()
def get(self, key):
  start_position = self.hash_function(key)
  current_position = start_position

  while self.slots[current_position] != ____:
    if self.slots[current_position] == ____:
      return self.data[current_position]
    current_position = self.____(current_position)
    if current_position == ____:
      return "Not Found"
  return "None wala Not Found"

# B. Chaining put() & rehash()
def put(self, key, value):
  bucket_index = self.hash_function(key)
  node_index = self.get_node_index(bucket_index, key)
  if node_index == ____:
    self.buckets[bucket_index].add(key, value)
    self.size += 1
    if (self.size / self.capacity) >= ____:
      self.rehash()
  else:
    node = self.buckets[bucket_index].get_node_at_index(node_index)
    node.value = ____
```

### Answers
- Linear Probing `get()`: `None`, `key`, `rehash`, `start_position`
- Chaining `put()`: `-1`, `2`, `value`

---

## 9. C++ Comparison

*(Added by AI, not from the video)* C++ `std::unordered_map` implements chaining with buckets and automatic rehashing on `max_load_factor` (default `1.0`) for `O(1)` average lookup, whereas `std::map` is a balanced Red-Black tree giving `O(log n)` lookup with sorted keys.

---

## 10. Glossary

- **Hash Function**: Maps a key of arbitrary type/size into a fixed array index range `[0, size - 1]`.
- **Collision**: When two distinct keys map to the same hash index.
- **Closed Addressing (Chaining)**: Keeping colliding keys at the same bucket index inside a linked list (`LL`).
- **Open Addressing**: Storing colliding keys in other open slots of the same array (linear or quadratic probing).
- **Linear Probing**: Probing `(h(k) + i') % size` step-by-step (`+1`) on collision.
- **Quadratic Probing**: Probing `(h(k) + i'^2) % size` (`+1, +4, +9, ...`) to reduce clustering.
- **Bucket / Bucket Index**: Each linked list in chaining, and the array index selecting it.
- **Load Factor ($\lambda$)**: Ratio `size / capacity` (stored items divided by total buckets).
- **Rehashing**: Doubling capacity and re-computing hash indices for all existing entries when load factor hits threshold.

---

## 11. Self-Test Questions

1. **Q**: Why does `Dictionary.make_array(capacity)` in chaining use a `for` loop with `L.append(LL())` instead of `[LL()] * capacity`?
   **A**: `[LL()] * capacity` copies the same `LL` object reference into every slot, so inserting into one bucket mutates all buckets at once.
2. **Q**: In Linear Probing `get(key)`, why are there two different "not found" returns (`"Not Found"` vs `"None wala Not Found"`)?
   **A**: `"None wala Not Found"` triggers when probing hits an empty `None` slot (proving the key was never inserted); `"Not Found"` triggers when the entire table is full and probing loops back to `start_position`.
3. **Q**: What breaks if you use `remove(key)` on a key whose bucket is empty in the repo's `LL` class?
   **A**: `LL.remove` evaluates `self.head.key == key` before checking `self.head == None`, raising an `AttributeError`.

---

## 12. VERIFY THIS

- **Quadratic probing missing from repo**: At `[07:33:07 | t=27187]`, the instructor says both linear probing and quadratic probing will be coded, but `hashing_linear_probing.ipynb` only implements linear probing.
- **Full-table infinite loop in linear probing**: `Dictionary.put()` lacks the `current_position == start_position` guard that `get()` has; inserting into a full table hangs forever.
- **Empty-bucket `AttributeError` in chaining**: `LL.remove()` checks `self.head.key == key` before `self.head == None`. Whether `del D1["java"]` in `hashing_via_chaining.ipynb` Cell 19 succeeded or crashed depended on `PYTHONHASHSEED` (whether `"java"` collided with `"c"`).
- **Colab cell execution order in `hashing_via_chaining.ipynb`**: Cell 20 (`D1.put("Java", 56)`) outputs `0.5` right before Cell 21 (`D1 = Dictionary(4)`), and Cell 22 outputs `0.666...` (which equals `2/3`, not `2/4`), showing cells were executed out of order in the recorded notebook.
- **Deletion size bug in chaining**: `Dictionary.__delitem__` does not decrement `self.size`, so `len(D1)` and `load_factor` remain stale after `del`.
- **String hash non-determinism**: Python randomizes string `hash()` per process (`PYTHONHASHSEED`), so exact slot/bucket positions for `"python"`, `"c"`, `"php"`, `"matlab"` differ across runs.


---

# Video 2, Part 5: Searching & Sorting (`09:24:04` - `11:41:16`)

Source: CampusX DSA using Python (`f9Aje_cN_CY`), `ch6_search_sort.txt`, and `searching_sorting.md`.

---

## Section Index

- `[09:24:15 | t=33855]` Linear Search: brute-force scan and `O(N)` complexity
- `[09:28:22 | t=34102]` Binary Search: sorted-array prerequisite and halving search space
- `[09:31:59 | t=34319]` Recursive Binary Search: implementation and debug trace
- `[09:40:04 | t=34804]` Amortizing sorting cost: `O(N log N) + K * O(log N)` across `K` searches
- `[09:41:41 | t=34901]` Weird Sorting Algos: `is_sorted`, Monkey Sort (Bogo Sort), and Sleep Sort
- `[09:51:23 | t=35483]` Bubble Sort: pass-by-pass intuition, bubbling, and `O(N^2)` complexity
- `[10:02:58 | t=36178]` Bubble Sort: coding from scratch and `O(1)` space complexity
- `[10:09:46 | t=36586]` Adaptive Sorting and Adaptive Bubble Sort (`flag` optimization)
- `[10:13:43 | t=36823]` Stability in sorting: why Bubble Sort is stable
- `[10:25:15 | t=37515]` Selection Sort: pass-by-pass minimum selection and `O(N)` swaps
- `[10:35:28 | t=38128]` Selection Sort: code, trace, and benchmark vs Bubble Sort
- `[10:51:20 | t=39080]` Selection Sort: non-adaptive and unstable properties
- `[10:57:26 | t=39446]` Merge Sort: divide-and-conquer intuition and visualization
- `[11:05:39 | t=39939]` Merge Sort: `merge_arrays` helper for two sorted lists
- `[11:13:39 | t=40419]` Merge Sort: recursive splitting, call-tree trace, and `O(N log N)` time
- `[11:27:26 | t=41246]` Merge Sort: `O(N)` space, in-place variant, non-adaptive & stable (Timsort mention)

---

## Complexity Comparison Table

| Algorithm | Best Time | Average Time | Worst Time | Space | Key Ops / Swaps | Stable? | Adaptive? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Linear Search | `O(1)` | `O(N)` | `O(N)` | `O(1)` | Up to `N` comparisons | N/A | N/A |
| Binary Search (Recursive) | `O(1)` | `O(log N)` | `O(log N)` | `O(log N)` (call stack) | Halves search space each step | N/A | N/A |
| Monkey Sort (Bogo Sort) | `O(N)` | Unbounded (infinite in lecture; `O(N * N!)` expected, added by AI, not from the video) | Infinite (`O(inf)`) | `O(1)` | Random shuffles + sorted check | No | Yes (0 shuffles if sorted) |
| Bubble Sort (Basic) | `O(N^2)` | `O(N^2)` | `O(N^2)` | `O(1)` | `N(N-1)/2` comps, up to `N(N-1)/2` swaps | Yes | No |
| Bubble Sort (Adaptive) | `O(N)` | `O(N^2)` | `O(N^2)` | `O(1)` | `N-1` comps in best case, `0` swaps | Yes | Yes (via `flag`) |
| Selection Sort | `O(N^2)` | `O(N^2)` | `O(N^2)` | `O(1)` | `N(N-1)/2` comps, `N-1` swaps (`O(N)`) | No | No |
| Merge Sort (Returning new list) | `O(N log N)` | `O(N log N)` | `O(N log N)` | `O(N)` (lecture notes `~2N` with slices + stack) | `log N` levels, `O(N)` merge per level | Yes (with `<=`; repo `<` breaks ties) | No |

Note on Binary Search space: The video focuses on time `O(log N)` and recursive implementation; `O(log N)` call-stack space is added by AI, not from the video (iterative binary search uses `O(1)` space).

---

## 1. Searching

### 1.1 Linear Search `[09:24:15 | t=33855]`

**Definition & When to Use**
Scan elements sequentially from index `0` to `len(arr) - 1` until `item` matches or the list ends.
Use on small lists, unsorted data, or one-off searches where sorting is not worth the cost.

**Diagram Spec**
```text
arr: [12, 34, 56,  1, 67, 100, 47, 99]   target = 100
idx:   0   1   2   3   4    5   6   7
       ^   ^   ^   ^   ^    ^
       check sequentially until match at idx=5 -> return 5
If end reached with no match -> return -1
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cell 2)
```python
def linear_search(arr, item):       # Define function taking list arr and target item
  for i in range(len(arr)):         # Loop index i from 0 to len(arr) - 1
    if arr[i] == item:              # Compare current element with target item
      return i                      # Match found: return index i immediately
  return -1                         # Loop finished without match: return -1
```

**Trace Table** (`arr = [12, 34, 56, 1, 67, 100, 47, 99]`, `item = 121`)
| `i` | `arr[i]` | `arr[i] == 121` | Action |
| :--- | :--- | :--- | :--- |
| 0 | 12 | False | Continue |
| 1 | 34 | False | Continue |
| 2 | 56 | False | Continue |
| 3 | 1 | False | Continue |
| 4 | 67 | False | Continue |
| 5 | 100 | False | Continue |
| 6 | 47 | False | Continue |
| 7 | 99 | False | End loop, return `-1` |

**Common Bugs**
- Returning `False` or `None` instead of `-1` when an element is missing (inconsistent with index `0` truthiness).
- Stopping early inside `else: return -1` on the first mismatch instead of checking the whole array.

**Rebuild-from-Memory**
```python
def linear_search(arr, item):
  for i in range(____):
    if ____ == item:
      return ____
  return ____
```
Answers: `len(arr)`, `arr[i]`, `i`, `-1`.

**C++ Comparison** (Added by AI, not from the video)
- `std::find(arr.begin(), arr.end(), item)` performs linear search on any container range and returns an iterator (`arr.end()` if missing).

---

### 1.2 Binary Search (Recursive) `[09:28:22 | t=34102]`

**Definition & When to Use**
Repeatedly split a sorted array in half by comparing the middle element against `item`, discarding half the search space each step.
Use when the array is already sorted or when searching `K` times (`K` large) so one `O(N log N)` sort pays off over `K * O(log N)` queries.

**Diagram Spec**
```text
Sorted arr: [12, 24, 35, 46, 57, 68, 80, 99, 100]   item = 100
Step 1: low=0, high=8 -> mid=4 (arr[4]=57 < 100) -> search right [5..8]
Step 2: low=5, high=8 -> mid=6 (arr[6]=80 < 100) -> search right [7..8]
Step 3: low=7, high=8 -> mid=7 (arr[7]=99 < 100) -> search right [8..8]
Step 4: low=8, high=8 -> mid=8 (arr[8]=100 == 100) -> return 8
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cell 5)
```python
def binary_search(arr, low, high, item):        # Take sorted arr, bounds low/high, and target item
  if low <= high:                               # Valid search window remains (at least 1 element)
    mid = (low + high) // 2                     # Integer midpoint index
    if arr[mid] == item:                        # Base case: midpoint matches target
      return mid                                # Return found index
    elif arr[mid] > item:                       # Target is smaller: must lie in left half
      return binary_search(arr, low, mid - 1, item)   # Recurse on [low .. mid-1]
    else:                                       # Target is larger: must lie in right half
      return binary_search(arr, mid + 1, high, item)  # Recurse on [mid+1 .. high]
  else:                                         # Search window exhausted (low > high)
    return -1                                   # Target not present
```

**Trace Table** (`arr = [12, 24, 35, 46, 57, 68, 80, 99, 100]`, search `100` then `200`, matching `[09:37:27]`-`[09:39:41]`)
| Target | Call | `low` | `high` | `mid` | `arr[mid]` | Branch |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `100` | 1 | 0 | 8 | 4 | 57 | `57 < 100` -> `low = mid + 1 = 5` |
| `100` | 2 | 5 | 8 | 6 | 80 | `80 < 100` -> `low = mid + 1 = 7` |
| `100` | 3 | 7 | 8 | 7 | 99 | `99 < 100` -> `low = mid + 1 = 8` |
| `100` | 4 | 8 | 8 | 8 | 100 | `100 == 100` -> return `8` |
| `200` | 5 | 9 | 8 | - | - | `low > high` -> return `-1` |

**Common Bugs**
- **Unsorted input**: Binary search silently skips elements on unsorted lists (e.g. searching `1` in `[12, 34, 56, 1, 67]` goes left because `56 > 1` and returns `-1`).
- **Wrong stop condition**: Using `if low < high:` skips the single-element case (`low == high`) and misses valid matches at the final step.
- **Off-by-one bounds**: Passing `high = len(arr)` instead of `len(arr) - 1` causes `IndexError`, and omitting `- 1` / `+ 1` on `mid` causes infinite recursion when `low == high` or `high = low + 1`.
- **Integer overflow in `mid`** (Added by AI, not from the video): Python ints have arbitrary precision, so `(low + high) // 2` will not overflow, but fixed-width languages require `low + (high - low) // 2`.

**Rebuild-from-Memory**
```python
def binary_search(arr, low, high, item):
  if ____:
    mid = ____
    if arr[mid] == item:
      return mid
    elif arr[mid] > item:
      return binary_search(arr, low, ____, item)
    else:
      return binary_search(arr, ____, high, item)
  else:
    return ____
```
Answers: `low <= high`, `(low + high) // 2`, `mid - 1`, `mid + 1`, `-1`.

**C++ Comparison** (Added by AI, not from the video)
- `std::binary_search(v.begin(), v.end(), item)` returns `bool`, `std::lower_bound` finds the first position `>= item`, and manual `mid` uses `low + (high - low) / 2` to avoid signed 32-bit `int` overflow.

---

## 2. Weird Sorting Algos (Monkey Sort & Sleep Sort) `[09:41:41 | t=34901]`

**Definition & When to Use**
Joke / interview-puzzle algorithms shown before serious sorting.
Never use in production; useful only to test reasoning about randomness (`Monkey Sort`) and time complexity.

- **Monkey Sort (Bogo Sort)**: Repeatedly shuffles the entire list at random until `is_sorted(arr)` returns `True`. Time complexity is unbounded/infinite in the worst case because random shuffles have no guarantee of hitting the sorted permutation.
- **Sleep Sort** (discussed verbally, no code in repo): Spawns parallel timers where each value `x` prints after sleeping `x` seconds. Breaks on negative numbers, large values, or thread scheduling jitter (Added by AI, not from the video).

**Diagram Spec**
```text
Monkey Sort: [12, 24, 11] -> is_sorted? False -> sleep(1) + shuffle -> [24, 11, 12] -> ... -> [11, 12, 24] -> True!
Sleep Sort:  [12, 24, 45, 5] -> start all timers -> 5 prints at 5s, 12 at 12s, 24 at 24s, 45 at 45s
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cells 7 & 10)
```python
def is_sorted(arr):                 # Check ascending order in O(N)
  sorted = True                     # Local flag (note: shadows built-in sorted)
  for i in range(len(arr) - 1):     # Stop at second-to-last index to avoid IndexError
    if arr[i] > arr[i+1]:           # Inversion found
      sorted = False                # Mark unsorted
  return sorted                     # Return result
```
```python
import time, random
def monkey_sort(arr):               # Bogo sort implementation
  while not is_sorted(arr):         # Repeat while array is not sorted
    time.sleep(1)                   # Pause 1 second (for demo visibility)
    random.shuffle(arr)             # Randomly permute arr in place
    print(arr)                      # Print current shuffle
  print(arr)                        # Print final sorted array
```

**Common Bugs**
- Using `range(len(arr))` in `is_sorted` causes `IndexError` on `arr[i+1]`.
- Running `monkey_sort` on lists larger than ~6 elements or in automated test suites causes near-infinite hangs.

**C++ Comparison** (Added by AI, not from the video)
- `std::is_sorted(v.begin(), v.end())` checks order in one pass, and `std::shuffle` with `std::mt19937` replaces Python's `random.shuffle`.

---

## 3. Sorting Algorithms

### 3.1 Bubble Sort (Basic & Adaptive) `[09:51:23 | t=35483]`

**Definition & When to Use**
Repeatedly compare adjacent elements across `N - 1` passes and swap out-of-order pairs so the largest element "bubbles" to the end each pass.
Use only for teaching or tiny/nearly-sorted inputs (with the adaptive `flag` check); too slow (`O(N^2)`) for large data.

**Diagram Spec**
```text
Pass 0 (compare j=0..N-2): [23, 12, 34, 11] -> [12, 23, 11, | 34]   (34 fixed at end)
Pass 1 (compare j=0..N-3): [12, 23, 11 | 34] -> [12, 11, | 23, 34]  (23 fixed)
Pass 2 (compare j=0..N-4): [12, 11 | 23, 34] -> [11, | 12, 23, 34]  (sorted)
Adaptive flag: if a pass makes 0 swaps (flag == 0), break early!
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cell 14)
```python
def bubble_sort(arr):                     # Adaptive Bubble Sort (in-place)
  for i in range(len(arr) - 1):           # Outer loop: up to N - 1 passes
    flag = 0                              # Track whether any swap occurred in pass i
    for j in range(len(arr) - 1 - i):     # Inner loop: last i elements are already placed
      if arr[j] > arr[j + 1]:             # Strict '>' keeps equal items in original order (stable)
        arr[j], arr[j + 1] = arr[j + 1], arr[j]  # Swap adjacent elements
        flag = 1                          # Record that a swap happened
    if flag == 0:                         # No swaps in full pass -> array is already sorted
      break                               # Early exit makes best case O(N)
  return arr                              # Return sorted list
```
(Basic non-adaptive Bubble Sort from `[10:02:58]` omits `flag = 0`, `flag = 1`, and `if flag == 0: break`.)

**Trace Table** (`arr = [12, 24, 45, 5, 16]` from repo Cell 12)
| Pass (`i`) | Comparisons (`j` count) | Array at End of Pass | Swaps (`flag`) |
| :--- | :--- | :--- | :--- |
| Start | - | `[12, 24, 45, 5, 16]` | - |
| `i = 0` | 4 (`j = 0..3`) | `[12, 24, 5, 16, 45]` | 2 (`flag = 1`) |
| `i = 1` | 3 (`j = 0..2`) | `[12, 5, 16, 24, 45]` | 2 (`flag = 1`) |
| `i = 2` | 2 (`j = 0..1`) | `[5, 12, 16, 24, 45]` | 1 (`flag = 1`) |
| `i = 3` | 1 (`j = 0`) | `[5, 12, 16, 24, 45]` | 0 (`flag = 0` -> `break`) |

**Common Bugs**
- Inner loop `range(len(arr) - i)` instead of `range(len(arr) - 1 - i)` causes `IndexError` at `arr[j + 1]`.
- Using `arr[j] >= arr[j + 1]` unnecessarily swaps equal elements, breaking stability and breaking adaptive early exit on duplicates.
- Initializing `flag = 0` outside the outer loop instead of resetting it every pass.

**Rebuild-from-Memory**
```python
def bubble_sort(arr):
  for i in range(len(arr) - 1):
    flag = ____
    for j in range(____):
      if arr[j] > arr[j + 1]:
        ____
        flag = 1
    if ____:
      break
  return arr
```
Answers: `0`, `len(arr) - 1 - i`, `arr[j], arr[j + 1] = arr[j + 1], arr[j]`, `flag == 0`.

**C++ Comparison** (Added by AI, not from the video)
- C++ has no built-in bubble sort; `std::sort` (introsort, `O(N log N)`) or `std::stable_sort` (merge sort, `O(N log N)`) are used instead of manual loops with `std::swap(arr[j], arr[j+1])`.

---

### 3.2 Selection Sort `[10:25:15 | t=37515]`

**Definition & When to Use**
In pass `i`, scan the unsorted suffix `[i+1 .. N-1]` to find the index `min` of the smallest element, then perform a single swap with `arr[i]`.
Use when memory writes/swaps are expensive (`O(N)` total swaps vs Bubble Sort's `O(N^2)` swaps), and stability is not required.

**Diagram Spec**
```text
arr: [8, 9, 1, 3, 7]
i=0: scan [9,1,3,7] -> min at idx 2 (val 1) -> swap arr[0], arr[2] -> [1 | 9, 8, 3, 7]
i=1: scan [8,3,7]   -> min at idx 3 (val 3) -> swap arr[1], arr[3] -> [1, 3 | 8, 9, 7]
i=2: scan [9,7]     -> min at idx 4 (val 7) -> swap arr[2], arr[4] -> [1, 3, 7 | 9, 8]
i=3: scan [8]       -> min at idx 4 (val 8) -> swap arr[3], arr[4] -> [1, 3, 7, 8, 9]
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cell 16)
```python
def selection_sort(arr):                  # In-place Selection Sort
  for i in range(len(arr) - 1):           # Fix positions 0 .. N-2 (last item is auto-placed)
    min = i                               # Assume index i holds smallest element (shadows built-in min)
    for j in range(i + 1, len(arr)):      # Scan remaining unsorted elements
      if arr[j] < arr[min]:               # Found smaller value at index j
        min = j                           # Update index of minimum
    arr[i], arr[min] = arr[min], arr[i]   # Place minimum at position i (1 swap per pass)
  return arr                              # Return sorted list
```

**Trace Table** (`arr = [8, 9, 1, 3, 7]` from lecture `[10:25:42]`)
| Pass (`i`) | Initial `min` (`arr[min]`) | `j` Scan Range | Final `min` | Swap | Array After Pass |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | 0 (`8`) | 1..4 | 2 (`1`) | `arr[0] <-> arr[2]` | `[1, 9, 8, 3, 7]` |
| 1 | 1 (`9`) | 2..4 | 3 (`3`) | `arr[1] <-> arr[3]` | `[1, 3, 8, 9, 7]` |
| 2 | 2 (`8`) | 3..4 | 4 (`7`) | `arr[2] <-> arr[4]` | `[1, 3, 7, 9, 8]` |
| 3 | 3 (`9`) | 4..4 | 4 (`8`) | `arr[3] <-> arr[4]` | `[1, 3, 7, 8, 9]` |

**Repo Benchmark Note** (`searching_sorting.md`, Cells 18-22)
- On 10,000 random integers, the lecture recorded Selection Sort taking ~3.41s (vs Bubble Sort ~8.34s) because Selection Sort does at most `N - 1` swaps.
- In the saved notebook output (Cell 21), `bubble_sort(L)` shows `0.0018s` because `L` had already been sorted in-place on an earlier run, triggering Bubble Sort's adaptive `O(N)` fast path!

**Common Bugs**
- Storing the minimum *value* instead of the minimum *index* (`min = arr[j]`), which breaks the final swap `arr[i], arr[min] = ...`.
- Swapping inside the inner `j` loop instead of once after the inner loop finishes (loses the `O(N)` swap advantage).
- Assuming Selection Sort is stable: swapping `arr[i]` across long distances jumps equal keys out of order (e.g. `[2a, 2b, 1]` -> `[1, 2b, 2a]`).

**Rebuild-from-Memory**
```python
def selection_sort(arr):
  for i in range(len(arr) - 1):
    min_idx = ____
    for j in range(____, len(arr)):
      if arr[j] < arr[min_idx]:
        min_idx = ____
    arr[i], arr[min_idx] = ____
  return arr
```
Answers: `i`, `i + 1`, `j`, `arr[min_idx], arr[i]`.

**C++ Comparison** (Added by AI, not from the video)
- `std::min_element(arr.begin() + i, arr.end())` paired with `std::iter_swap` implements selection sort cleanly in two lines.

---

### 3.3 Merge Sort `[10:57:26 | t=39446]`

**Definition & When to Use**
Divide-and-conquer algorithm: recursively split `arr` in half until single-element lists remain, then merge pairs of sorted halves into a sorted result.
Use for general-purpose guaranteed `O(N log N)` worst-case sorting and when stability is needed (`Timsort`, Python's default `sort()`, combines Merge Sort and Insertion Sort).

**Diagram Spec**
```text
Split phase:                 [2, 1, 5, 8, 9, 6, 7, 4]
                            /                        \
                   [2, 1, 5, 8]                    [9, 6, 7, 4]
                   /          \                    /          \
               [2, 1]        [5, 8]            [9, 6]        [7, 4]
               /    \        /    \            /    \        /    \
             [2]    [1]    [5]    [8]        [9]    [6]    [7]    [4]
               \    /        \    /            \    /        \    /
Merge phase:   [1, 2]        [5, 8]            [6, 9]        [4, 7]
                   \          /                    \          /
                   [1, 2, 5, 8]                    [4, 6, 7, 9]
                            \                        /
                            [1, 2, 4, 5, 6, 7, 8, 9]
```

**Exact Code & Line-by-Line Explanation** (`searching_sorting.md`, Cell 24 + Lecture `[11:13:39]` working `merge_sort`)
```python
def merge_arrays(arr1, arr2):             # Merge two already-sorted lists into one sorted list
  i = 0                                   # Pointer for arr1
  j = 0                                   # Pointer for arr2
  new_arr = []                            # Output list (adds O(N) space)
  while i < len(arr1) and j < len(arr2):  # While both lists have unmerged items
    if arr1[i] < arr2[j]:                 # Note: use '<=' to preserve stability on equal keys
      new_arr.append(arr1[i])             # Take smaller item from arr1
      i += 1                              # Advance arr1 pointer
    else:
      new_arr.append(arr2[j])             # Take item from arr2
      j += 1                              # Advance arr2 pointer
  while i < len(arr1):                    # Copy any leftover items from arr1
    new_arr.append(arr1[i])
    i += 1
  while j < len(arr2):                    # Copy any leftover items from arr2
    new_arr.append(arr2[j])
    j += 1
  return new_arr                          # Return merged sorted list
```
```python
def merge_sort(arr):                      # Working recursive Merge Sort from lecture [11:13:39]
  if len(arr) <= 1:                       # Base case: 0 or 1 element is already sorted
    return arr
  mid = len(arr) // 2                     # Split midpoint
  left = arr[:mid]                        # Left slice
  right = arr[mid:]                       # Right slice
  left = merge_sort(left)                 # Recursively sort left half and capture return value
  right = merge_sort(right)               # Recursively sort right half and capture return value
  return merge_arrays(left, right)        # Merge sorted halves and return
```

**Trace Table** (Merging `[1, 2, 6, 7, 8]` and `[2, 3, 5]` from repo Cell 25)
| Step | `i` | `j` | Comparison | Appended | `new_arr` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 0 | 0 | `1 < 2` (True) | `1` | `[1]` |
| 2 | 1 | 0 | `2 < 2` (False) | `2` (from `arr2`) | `[1, 2]` |
| 3 | 1 | 1 | `2 < 3` (True) | `2` (from `arr1`) | `[1, 2, 2]` |
| 4 | 2 | 1 | `6 < 3` (False) | `3` | `[1, 2, 2, 3]` |
| 5 | 2 | 2 | `6 < 5` (False) | `5` | `[1, 2, 2, 3, 5]` |
| 6 | 2 | 3 | `j == len(arr2)` -> leftover `arr1` loop | `6, 7, 8` | `[1, 2, 2, 3, 5, 6, 7, 8]` |

(Notice at Step 2: because `merge_arrays` uses `<` instead of `<=`, `arr2[0]` was picked before `arr1[1]`, which violates stability when elements carry satellite data.)

**Common Bugs (including Original Repo Cell 27 Bugs)**
- **Repo Cell 27 missing base case**: `if len(left) == 1 and len(right) == 1:` fails for `len(arr) <= 1` (infinite recursion -> `RecursionError`) and fails for `len(arr) >= 3`.
- **Repo Cell 27 discarded returns**: Calling `merge_sort(left)` and `merge_sort(right)` without assigning their return values or returning `merge_arrays(left, right)` returns `None`.
- **Forgetting leftover loops in `merge_arrays`**: Stopping after `while i < len(arr1) and j < len(arr2):` drops trailing elements from the longer/remaining list.
- **Forgetting `i += 1` / `j += 1` in leftover loops**: Happened live in lecture (`[11:13:00]`), causing an infinite loop.
- **Strict `<` in `merge_arrays`**: Breaks stability on equal keys (should be `<=` so left subarray ties win).

**Rebuild-from-Memory**
```python
def merge_sort(arr):
  if ____:
    return arr
  mid = len(arr) // 2
  left = merge_sort(____)
  right = merge_sort(____)
  return ____
```
Answers: `len(arr) <= 1`, `arr[:mid]`, `arr[mid:]`, `merge_arrays(left, right)`.

**C++ Comparison** (Added by AI, not from the video)
- `std::stable_sort(v.begin(), v.end())` uses merge sort under the hood (with `O(N)` buffer when available), and `std::merge` merges two sorted ranges.

---

## Glossary

- **Pass**: One end-to-end scan over the active portion of the array (`i` loop iteration).
- **Adaptive Algorithm**: A sorting algorithm that exploits existing order in the input so best-case time improves (e.g. `O(N)` for adaptive Bubble Sort).
- **Stable Algorithm**: A sorting algorithm that preserves the relative order of elements with equal keys.
- **In-Place Algorithm**: Modifies the original array using `O(1)` extra memory (excluding recursion stack) rather than allocating new arrays.
- **Divide and Conquer**: Splitting a problem into smaller subproblems, solving recursively, and combining results (Merge Sort).
- **Timsort**: Hybrid sorting algorithm built on Insertion Sort and Merge Sort; used as Python's built-in `sort()` / `sorted()`.

---

## Self-Test Questions

1. **Why is Binary Search still worthwhile if sorting costs `O(N log N)`?**
   - Answer: You sort once (`O(N log N)`) and search `K` times (`K * O(log N)`). When `K` is large, the amortized search cost beats running `K` linear searches (`K * O(N)`).
2. **Which quadratic sort does fewer swaps on random data, and which is faster on an already-sorted list?**
   - Answer: Selection Sort does only `O(N)` swaps (`N - 1`), making it faster than Bubble Sort on random data. Adaptive Bubble Sort (`flag`) finishes in `O(N)` (1 pass, 0 swaps) on an already-sorted list, whereas Selection Sort still takes `O(N^2)`.
3. **Why did `merge_sort` in repo Cell 27 return `None` or crash with `RecursionError`?**
   - Answer: It lacked a `len(arr) <= 1` base case (causing `RecursionError` on size 1) and failed to assign or return `merge_arrays(merge_sort(left), merge_sort(right))` in the `else` branch.

---

## VERIFY THIS

- **Repo Cell 27 (`merge_sort`) is broken**: Must be fixed (`if len(arr) <= 1: return arr` and `return merge_arrays(merge_sort(left), merge_sort(right))`) to run on lists of size != 2.
- **Repo Cell 24 (`merge_arrays`) stability mismatch**: Uses `arr1[i] < arr2[j]`, whereas lecture `[11:39:48]` states Merge Sort is stable because left-subarray ties come first (`<=` is required).
- **Repo Cell 28**: Contains pseudocode (`SyntaxError: ignored`), not runnable Python.
- **Repo Cell 21 timing**: Shows `bubble_sort(L)` taking `0.0018s` (vs `3.41s` for `selection_sort`), because Cell 21 was re-executed on `L` after `L` was already sorted in-place (lecture `[10:48:29]` originally showed `8.34s` for Bubble Sort).
- **Lecture `[11:29:06]` in-place Merge Sort**: Nitish sketched an in-place `merge_arrays(arr1, arr2, arr)` variant verbally/on-screen to reduce `~2N` auxiliary list space to `O(N)` stack space, but did not save it in `searching_sorting.md` (note: slicing `arr[:mid]` and `arr[mid:]` still allocates `O(N)` temporary slice memory, Added by AI, not from the video).
- **Extra cells in `searching_sorting.md`**: Cells 29-33 contain `quick_sort` and `partition`, which are outside the Part 5 video range (`09:24:04` - `11:41:16`).
