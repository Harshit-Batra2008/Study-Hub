# Video 1 Study Notes: Binary Search Trees, Hash Tables, and Python Dictionaries

**Source:** freeCodeCamp / Jovian DSA in Python by Aakash N S (Video ID: `pkYVOmU3MgA`)  
**Scope:** Lesson 2 (`02:33:29 - 04:30:33`, `t=9209 - t=16233`) and Assignment 2 (`04:30:33 - 05:16:47`, `t=16233 - t=19007`).  
**Code Status:** All code blocks are **reconstructed from narration - verify**, because the linked Jovian notebooks returned HTTP 502.  
**Extracted Runnable Files:**
- [01_user_database_brute.py](file:///c:/Users/Nidhi/Downloads/python/code/video1/01_user_database_brute.py)
- [02_binary_tree.py](file:///c:/Users/Nidhi/Downloads/python/code/video1/02_binary_tree.py)
- [03_bst_and_treemap.py](file:///c:/Users/Nidhi/Downloads/python/code/video1/03_bst_and_treemap.py)
- [04_hash_tables.py](file:///c:/Users/Nidhi/Downloads/python/code/video1/04_hash_tables.py)

---

## Note on Linked Lists

Linked Lists are **NOT** taught in this video recording.
- They are only referenced as an external notebook (`jovian.ai/aakashns/python-classes-and-linked-lists`, which returned HTTP 502).
- The only mention of linked lists in the scoped transcripts occurs at `05:14:25` (`t=18865`), where **separate chaining** is briefly described as maintaining a linked list at each hash table index to resolve collisions.
- No linked-list video timestamps or code implementations exist in these segments.

---

## Exact Section Breakdown

| Start | End | Timestamp (s) | Title |
| :--- | :--- | :--- | :--- |
| `02:33:30` | `02:40:18` | `t=9210 - t=9618` | Lesson 2 intro, 100M user profile problem, and problem-solving method |
| `02:40:18` | `02:47:42` | `t=9618 - t=10062` | Python classes refresher (`User`, `__init__`, methods, `__repr__`, `__str__`) |
| `02:47:42` | `02:58:09` | `t=10062 - t=10689` | Sample inputs, edge cases, and brute-force sorted list `UserDatabase` |
| `02:58:09` | `03:04:27` | `t=10689 - t=11067` | Brute-force `O(N)` complexity analysis and 100M-row loop benchmark (~10s) |
| `03:04:27` | `03:14:00` | `t=11067 - t=11640` | Binary tree & BST theory, `height <= log2(N) + 1` derivation, real-world uses |
| `03:14:00` | `03:27:16` | `t=11640 - t=12436` | `TreeNode`, `parse_tuple`, `tree_to_tuple`, and `display_keys` |
| `03:27:16` | `03:36:12` | `t=12436 - t=12972` | Traversals (in-order, pre-order, post-order), `tree_height`, `tree_size`, encapsulation |
| `03:36:12` | `03:57:31` | `t=12972 - t=14251` | BSTs: `is_bst`, `BSTNode`, `insert`, `find`, `update`, `list_all`, and skewed trees |
| `03:57:31` | `04:12:55` | `t=14251 - t=15175` | Balancing: `is_balanced`, `make_balanced_bst`, `balance_bst`, `O(log N)` vs `O(N)` |
| `04:12:55` | `04:22:37` | `t=15175 - t=15757` | Python-friendly `TreeMap` (`__setitem__`, `__getitem__`, `__iter__`, `__len__`) |
| `04:22:37` | `04:30:33` | `t=15757 - t=16233` | Self-balancing trees (AVL rotations, Red-Black, B-Trees) and Lesson 2 summary |
| `04:30:33` | `04:38:54` | `t=16233 - t=16734` | Assignment 2 intro and Python `dict` operations refresher |
| `04:38:54` | `04:54:45` | `t=16734 - t=17685` | Fixed-size list (`4096`), `get_index` hashing with `ord()`, pure functions, list comprehension |
| `04:54:45` | `05:03:08` | `t=17685 - t=18188` | `BasicHashTable` (`insert`, `find`, `update`, `list_all`) and unit assertions |
| `05:03:08` | `05:11:23` | `t=18188 - t=18683` | Collisions (`listen` vs `silent`), `get_valid_index`, and `ProbingHashTable` |
| `05:11:23` | `05:16:47` | `t=18683 - t=19007` | Pythonic dunder methods, tombstones, dynamic resizing, separate chaining, complexity |

---

## TL;DR (5 Bullets)

1. A sorted Python list makes `insert`, `find`, and `update` take `O(N)` time (~10s for 100M users), which stalls backend servers.
2. A **Binary Search Tree (BST)** keeps smaller keys left and larger keys right at every node; when **balanced**, height is `O(log N)` (~26-27 steps for 100M users, microseconds).
3. Unbalanced (skewed) BSTs degrade to `O(N)` height; `balance_bst` fixes this by extracting sorted pairs (`list_all`, in-order) and recursively picking the middle (`make_balanced_bst`), while **AVL trees** maintain `O(log N)` inserts via constant-time rotations.
4. A **Hash Table** maps keys to list indices in `O(1)` average time using a hash function (`sum(ord(c)) % len(data_list)`), avoiding comparisons across the dataset.
5. Hash **collisions** (`"listen"` and `"silent"` both hash to `655`) overwrite data unless resolved via **linear probing** (scan forward with wrap-around) or **separate chaining** (linked list per bucket).

---

## 5-Minute Revision Summary

- **Problem (`02:38:00`):** Store 100M user profiles (`username`, `name`, `email`) supporting fast `insert`, `find`, `update`, and sorted `list_all`.
- **Brute Force (`02:50:35`):** Sorted list `UserDatabase`. `list_all` is `O(1)` (returns list), but `insert`/`find`/`update` are `O(N)`.
- **Binary Tree (`03:14:00`):** `TreeNode(key)` with `left`, `right`. Build quickly from tuples `(left, key, right)` using recursion (`parse_tuple`).
- **Traversals (`03:27:16`):**
  - **In-order:** Left -> Node -> Right (yields sorted order on a BST).
  - **Pre-order:** Node -> Left -> Right.
  - **Post-order:** Left -> Right -> Node.
- **BST & Balance (`03:36:12`):** `BSTNode` adds `value` and `parent`. Balanced means `|height(left) - height(right)| <= 1` at every node. `TreeMap` wraps a balanced BST using `__setitem__`, `__getitem__`, `__iter__`, `__len__`.
- **Hash Table (`04:36:49`):** Fixed array (`MAX_HASH_TABLE_SIZE = 4096`) storing `(key, value)` tuples. `get_index` computes hash index modulo `len(data_list)`.
- **Linear Probing (`05:04:51`):** `get_valid_index` starts at `get_index` and advances `(idx + 1) % len(data_list)` until hitting `None` (empty slot) or matching `key`. Average ops are `O(1)` with resizing; worst case with full collisions is `O(N)`.

---

## Part 1: Binary Trees & Binary Search Trees (BSTs)

### What It Is & When to Use It
- **What it is:** A hierarchical node structure where each node has at most two children (`left`, `right`); in a BST, all left-subtree keys are `< node.key` and all right-subtree keys are `> node.key`.
- **When to use it:** Use a balanced BST (`TreeMap`, C++/Java `map`) when you need both fast `O(log N)` lookup/insert/update AND **sorted-order iteration** or range queries.

### Complexity Table

| Operation | Brute Force (Sorted List) | Unbalanced (Skewed) BST | Balanced BST (rebuild on insert) | Self-Balancing BST (AVL) |
| :--- | :--- | :--- | :--- | :--- |
| **Search (`find`)** | `O(N)` (`02:59:01`) | `O(N)` (`03:51:20`) | `O(log N)` (`04:09:37`) | `O(log N)` (`04:25:48`) |
| **Insert** | `O(N)` (`02:59:01`) | `O(N)` (`03:51:20`) | `O(N)` (`04:09:37`, rebuilds tree) | `O(log N)` (`04:25:48`, rotations) |
| **Update** | `O(N)` (`02:59:01`) | `O(N)` (`03:55:20`) | `O(log N)` (`04:09:37`) | `O(log N)` (`04:25:48`) |
| **Delete** | `O(N)` *(inferred)* | `O(N)` *(inferred)* | `O(N)` *(exercise at `04:28:57`)* | `O(log N)` *(mentioned at `04:22:53`)* |
| **Traverse (`list_all`)** | `O(1)` to return list; `O(N)` to iterate (`02:59:18`) | `O(N)` (`03:57:13`, `04:09:37`) | `O(N)` (`04:09:37`) | `O(N)` *(same traversal)* |
| **Space (Auxiliary / Total)** | `O(1)` per op (`02:59:35`) / `O(N)` total | `O(N)` recursion stack worst case / `O(N)` total | `O(log N)` stack (`O(N)` for `list_all` rebuild) / `O(N)` total | `O(log N)` stack / `O(N)` total |

*(Note: Space complexities beyond the video's `O(1)` op-space note at `02:59:35` and `list_all` exercise at `03:57:13` are marked from standard analysis.)*

### Code Chunks & Line-by-Line Explanations

#### Chunk 1: `TreeNode` & `parse_tuple` (`03:14:51` - `03:21:59`, `t=11691 - t=12119`) `[reconstructed from narration - verify]`
```python
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

def parse_tuple(data):
    if isinstance(data, tuple) and len(data) == 3:
        node = TreeNode(data[1])
        node.left = parse_tuple(data[0])
        node.right = parse_tuple(data[2])
    elif data is None:
        node = None
    else:
        node = TreeNode(data)
    return node
```
- `TreeNode.__init__`: Stores `key` and initializes empty `left` and `right` child pointers (`None`).
- `if isinstance(data, tuple) and len(data) == 3`: Checks if `data` represents `(left_subtree, key, right_subtree)`.
- `node = TreeNode(data[1])`: Creates the current node from the middle element.
- `node.left = parse_tuple(data[0])` / `node.right = parse_tuple(data[2])`: Recursively builds left and right subtrees.
- `elif data is None`: Base case for a missing child (`None`).
- `else: node = TreeNode(data)`: Base case for a leaf value (single number or string).

#### Chunk 2: Traversals, Height, and Size (`03:31:10` - `03:33:55`, `t=12670 - t=12835`) `[reconstructed from narration - verify]`
```python
def traverse_in_order(node):
    if node is None:
        return []
    return traverse_in_order(node.left) + [node.key] + traverse_in_order(node.right)

def tree_height(node):
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))

def tree_size(node):
    if node is None:
        return 0
    return 1 + tree_size(node.left) + tree_size(node.right)
```
- `traverse_in_order`: Returns `[]` at `None`; otherwise concatenates left subtree keys, `[node.key]`, and right subtree keys.
- `tree_height`: Counts nodes on the longest root-to-leaf path (`0` for empty, `1 + max(left, right)`).
- `tree_size`: Counts total nodes (`0` for empty, `1 + left_size + right_size`).

#### Chunk 3: `is_bst` & `remove_none` (`03:37:54` - `03:40:14`, `t=13074 - t=13214`) `[reconstructed from narration - verify]`
```python
def remove_none(nums):
    return [x for x in nums if x is not None]

def is_bst(node):
    if node is None:
        return True, None, None
    is_bst_l, min_l, max_l = is_bst(node.left)
    is_bst_r, min_r, max_r = is_bst(node.right)
    is_bst_node = (
        is_bst_l and is_bst_r and
        (max_l is None or node.key > max_l) and
        (min_r is None or node.key < min_r)
    )
    min_key = min(remove_none([min_l, node.key, min_r]))
    max_key = max(remove_none([max_l, node.key, max_r]))
    return is_bst_node, min_key, max_key
```
- `remove_none`: Strips `None` before calling `min()` or `max()`, avoiding `TypeError`.
- `is_bst(node)` base case: An empty tree is trivially a valid BST with `(True, None, None)`.
- `is_bst_node`: Verifies both subtrees are BSTs, `node.key` exceeds the **largest** key on the left, and `node.key` is less than the **smallest** key on the right.
- `min_key`, `max_key`: Tracks global min and max across the subtree for parent checks.

#### Chunk 4: `BSTNode`, `insert`, `find`, `update`, `list_all` (`03:42:04` - `03:57:13`, `t=13324 - t=14233`) `[reconstructed from narration - verify]`
```python
class BSTNode:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None

def insert(node, key, value):
    if node is None:
        node = BSTNode(key, value)
    elif key < node.key:
        node.left = insert(node.left, key, value)
        node.left.parent = node
    elif key > node.key:
        node.right = insert(node.right, key, value)
        node.right.parent = node
    return node

def find(node, key):
    if node is None:
        return None
    if key == node.key:
        return node
    if key < node.key:
        return find(node.left, key)
    if key > node.key:
        return find(node.right, key)

def update(node, key, value):
    target = find(node, key)
    if target is not None:
        target.value = value

def list_all(node):
    if node is None:
        return []
    return list_all(node.left) + [(node.key, node.value)] + list_all(node.right)
```
- `BSTNode`: Adds `value` (payload) and `parent` (upward pointer) to `key`, `left`, `right`.
- `insert`: Recurses left or right until hitting `None`, creates `BSTNode`, updates `parent`, and returns the root pointer.
- `find`: Compares `key` against `node.key` and follows one branch down (`None` if missing).
- `update`: Reuses `find` (DRY principle, `03:54:45`) and overwrites `target.value`.
- `list_all`: In-order traversal returning `(key, value)` pairs sorted by `key`.

#### Chunk 5: `is_balanced`, `make_balanced_bst`, `balance_bst`, and `TreeMap` (`03:59:06` - `04:16:43`, `t=14346 - t=15403`) `[reconstructed from narration - verify]`
```python
def is_balanced(node):
    if node is None:
        return True, 0
    balanced_l, height_l = is_balanced(node.left)
    balanced_r, height_r = is_balanced(node.right)
    balanced = balanced_l and balanced_r and abs(height_l - height_r) <= 1
    height = 1 + max(height_l, height_r)
    return balanced, height

def make_balanced_bst(data, lo=0, hi=None, parent=None):
    if hi is None:
        hi = len(data) - 1
    if lo > hi:
        return None
    mid = (lo + hi) // 2
    key, value = data[mid]
    root = BSTNode(key, value)
    root.parent = parent
    root.left = make_balanced_bst(data, lo, mid - 1, root)
    root.right = make_balanced_bst(data, mid + 1, hi, root)
    return root

def balance_bst(node):
    return make_balanced_bst(list_all(node))
```
- `is_balanced`: Checks both subtrees are balanced and `|height_l - height_r| <= 1`.
- `make_balanced_bst`: Picks `mid` as root, builds left subtree from `[lo, mid-1]` and right from `[mid+1, hi]`. Note: transcript at `04:05:31` misspoke `"low becomes less than high"`; correct base case is `lo > hi`.
- `balance_bst`: Extracts sorted list via `list_all` and rebuilds balanced tree via `make_balanced_bst`.

```python
class TreeMap:
    def __init__(self):
        self.root = None

    def __setitem__(self, key, value):
        node = find(self.root, key)
        if not node:
            self.root = insert(self.root, key, value)
            self.root = balance_bst(self.root)
        else:
            update(self.root, key, value)

    def __getitem__(self, key):
        node = find(self.root, key)
        return node.value if node else None

    def __iter__(self):
        return (x for x in list_all(self.root))

    def __len__(self):
        return tree_size(self.root)
```
- `__setitem__`: Enables `treemap[key] = val`; updates if found, otherwise inserts and rebalances.
- `__getitem__`: Enables `treemap[key]`; returns `node.value` or `None`.
- `__iter__`: Returns a generator over `list_all(self.root)` so `for k, v in treemap:` and `list(treemap)` work.
- `__len__`: Enables `len(treemap)` using `tree_size`.

### Step-by-Step Trace Table (BST `find("hemanth")` and `insert("tanya")`)

Tree from video (`03:45:58`, `03:51:54`):
Root = `"jadhesh"`, left = `"biraj"` (`"aakash"`, `"hemanth"`), right = `"sonaksh"` (`"siddhant"`, `"vishal"`).

| Step | Operation | Current `node.key` | Comparison | Next Pointer / Action | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `find(tree, "hemanth")` | `"jadhesh"` | `"hemanth" < "jadhesh"` | Move to `node.left` (`"biraj"`) | Continue |
| 2 | `find(node, "hemanth")` | `"biraj"` | `"hemanth" > "biraj"` | Move to `node.right` (`"hemanth"`) | Continue |
| 3 | `find(node, "hemanth")` | `"hemanth"` | `"hemanth" == "hemanth"` | Return `node` | Found `"hemanth"` in 2 steps |
| 1 | `insert(tree, "tanya", val)` | `"jadhesh"` | `"tanya" > "jadhesh"` | Recurse `node.right` (`"sonaksh"`) | Continue |
| 2 | `insert(node, "tanya", val)` | `"sonaksh"` | `"tanya" > "sonaksh"` | Recurse `node.right` (`"vishal"`) | Continue |
| 3 | `insert(node, "tanya", val)` | `"vishal"` | `"tanya" < "vishal"` | Recurse `node.left` (`None`) | Continue |
| 4 | `insert(None, "tanya", val)` | `None` | Base case `node is None` | Create `BSTNode("tanya", val)` | Attached as `vishal.left`; `parent = vishal` |

### Common Bugs (BSTs)
- **Checking only immediate children in `is_bst`:** Checking `node.left.key < node.key < node.right.key` fails if a deep descendant in the left subtree is larger than the root. Must compare against `max_l` and `min_r`.
- **Inserting sorted keys sequentially:** Inserting `"aakash"`, `"biraj"`, `"hemanth"`, ... in order builds a right-skewed chain of height `N`, degrading operations to `O(N)`.
- **Forgetting to assign returned root or `parent`:** Calling `insert(root, k, v)` without `root = insert(root, k, v)` loses the initial root when `root` was `None`.
- **`min`/`max` with `None`:** Calling `min([None, key, None])` crashes in Python; always filter via `remove_none`.
- **Base case flip in `make_balanced_bst`:** Stopping on `lo < hi` instead of `lo > hi` drops leaf nodes when `lo == hi`.

### Rebuild It From Memory (BST)
```python
def is_bst(node):
    if node is None:
        return ____
    is_bst_l, min_l, max_l = is_bst(node.left)
    is_bst_r, min_r, max_r = is_bst(node.right)
    is_bst_node = (
        is_bst_l and is_bst_r and
        (max_l is None or ____) and
        (min_r is None or ____)
    )
    min_key = min(remove_none([min_l, node.key, min_r]))
    max_key = max(remove_none([max_l, node.key, max_r]))
    return is_bst_node, min_key, max_key

def make_balanced_bst(data, lo=0, hi=None, parent=None):
    if hi is None:
        hi = len(data) - 1
    if ____:
        return None
    mid = ____
    key, value = data[mid]
    root = BSTNode(key, value)
    root.parent = parent
    root.left = make_balanced_bst(data, ____, ____, root)
    root.right = make_balanced_bst(data, ____, ____, root)
    return root
```

<details>
<summary>Show Answers (BST Rebuild)</summary>

1. `True, None, None`
2. `node.key > max_l`
3. `node.key < min_r`
4. `lo > hi`
5. `(lo + hi) // 2`
6. `lo, mid - 1`
7. `mid + 1, hi`

</details>

### C++ Equivalent (Added by AI, not from the video)
- **Added by AI, not from the video:** `struct BSTNode { string key; User* value; BSTNode *left = nullptr, *right = nullptr, *parent = nullptr; };` (and `std::map<string, User>` in the C++ STL uses a self-balancing Red-Black BST).

---

## Part 2: Hash Tables & Python Dictionaries

### What It Is & When to Use It
- **What it is:** An array-backed key-value structure that uses a hash function to map any key directly to a numeric list index, resolving index collisions via probing or chaining.
- **When to use it:** Use a hash table (`dict` in Python) when you want `O(1)` average-case lookup, insertion, update, and deletion by exact key and do **not** need keys stored in sorted order.

### Complexity Table

| Operation | Average Case (Good Hash + Resizing) | Worst Case (All Keys Collide) |
| :--- | :--- | :--- |
| **Search (`find`)** | `O(1)` (`05:15:00`) | `O(N)` (`05:15:16`) |
| **Insert** | `O(1)` (`05:15:00`) | `O(N)` (`05:15:16`) |
| **Update** | `O(1)` (`05:15:00`) | `O(N)` (`05:15:16`) |
| **Delete (with Tombstones)** | `O(1)` (`05:15:00`, optional exercise at `05:13:37`) | `O(N)` (`05:15:16`) |
| **List All Keys (`list_all`)** | `O(N)` (`05:15:00`, iterates `data_list`) | `O(N)` (`05:15:00`) |
| **Space** | `O(M)` where `M` is table capacity *(inferred)* | `O(M)` *(inferred)* |

### Code Chunks & Line-by-Line Explanations

#### Chunk 1: `get_index` Hash Function (`04:45:03` - `04:49:02`, `t=17103 - t=17342`) `[reconstructed from narration - verify]`
```python
MAX_HASH_TABLE_SIZE = 4096

def get_index(data_list, a_string):
    result = 0
    for a_character in a_string:
        a_number = ord(a_character)
        result += a_number
    list_index = result % len(data_list)
    return list_index
```
- `MAX_HASH_TABLE_SIZE = 4096`: Default fixed array size (`[None] * 4096`).
- `result = 0`: Accumulator for character codes.
- `a_number = ord(a_character)`: Converts each character into its Unicode/ASCII integer code.
- `result % len(data_list)`: Wraps the sum into `[0, len(data_list) - 1]` using the passed-in `data_list` length (keeping `get_index` a **pure function**, not hardcoded to `MAX_HASH_TABLE_SIZE`).

#### Chunk 2: `BasicHashTable` (`04:55:04` - `05:00:24`, `t=17704 - t=18024`) `[reconstructed from narration - verify]`
```python
class BasicHashTable:
    def __init__(self, max_size=MAX_HASH_TABLE_SIZE):
        self.data_list = [None] * max_size

    def insert(self, key, value):
        idx = get_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def find(self, key):
        idx = get_index(self.data_list, key)
        kv = self.data_list[idx]
        if kv is None:
            return None
        key, value = kv
        return value

    def update(self, key, value):
        idx = get_index(self.data_list, key)
        self.data_list[idx] = (key, value)

    def list_all(self):
        return [kv[0] for kv in self.data_list if kv is not None]
```
- `__init__`: Creates an instance-specific list `[None] * max_size` (avoids sharing a mutable global list across instances).
- `insert` / `update`: Computes `idx` and writes the `(key, value)` tuple directly into `self.data_list[idx]`.
- `find`: Checks `if kv is None` before unpacking `key, value = kv` so empty slots do not raise a `TypeError`.
- `list_all`: Uses a list comprehension to return `kv[0]` for every non-`None` slot.

#### Chunk 3: `get_valid_index` & `ProbingHashTable` (`05:06:12` - `05:09:05`, `t=18372 - t=18545`) `[reconstructed from narration - verify]`
```python
def get_valid_index(data_list, key):
    idx = get_index(data_list, key)
    while True:
        kv = data_list[idx]
        if kv is None:
            return idx
        k, v = kv
        if k == key:
            return idx
        idx += 1
        if idx == len(data_list):
            idx = 0
```
- Starts at `idx = get_index(data_list, key)`.
- `if kv is None`: Found an empty slot (used for `insert`, or signals missing key in `find`).
- `if k == key`: Found the existing key (used for `find` and `update`).
- `idx += 1` and `if idx == len(data_list): idx = 0`: Moves linearly to the next slot and wraps around to `0` at the end of `data_list`.
- `ProbingHashTable`: Identical to `BasicHashTable`, except `insert`, `find`, and `update` call `get_valid_index(self.data_list, key)` instead of `get_index(self.data_list, key)`.

### Step-by-Step Trace Table (Linear Probing: `"listen"` & `"silent"`)

Using `table = ProbingHashTable()` (`max_size = 4096`). Both `"listen"` and `"silent"` sum to ASCII `108+105+115+116+101+110 = 655` (`05:03:42`).

| Step | Call | `get_index` | `idx` Checked | `data_list[idx]` | Action / Probe | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `insert("listen", 99)` | `655` | `655` | `None` | Empty slot found; return `655` | `data_list[655] = ("listen", 99)` |
| 2 | `insert("silent", 200)` | `655` | `655` | `("listen", 99)` | Occupied and `"listen" != "silent"`; `idx += 1` | Probe `656` |
| 3 | `insert("silent", 200)` | `655` | `656` | `None` | Empty slot found; return `656` | `data_list[656] = ("silent", 200)` |
| 4 | `find("silent")` | `655` | `655` | `("listen", 99)` | Key mismatch; `idx += 1` | Probe `656` |
| 5 | `find("silent")` | `655` | `656` | `("silent", 200)` | Key matches `"silent"`; return `656` | Returns `200` |
| 6 | `find("tinsel")` | `655` | `655` -> `656` -> `657` | `None` at `657` | Empty slot hit -> key absent | Returns `None` |

### Common Bugs (Hash Tables)
- **Using global `MAX_HASH_TABLE_SIZE` inside `get_index`:** Breaks `get_index` on smaller/larger tables (e.g., `len = 48` returns `585` instead of `9`, causing `IndexError`).
- **Sharing a global `data_list` in `__init__`:** Writing `self.data_list = data_list` makes every hash table instance mutate the same list.
- **Unpacking `None` in `find`:** Doing `k, v = self.data_list[idx]` without checking `if kv is None` throws `TypeError: cannot unpack non-iterable NoneType object`.
- **Overwriting on collision (`BasicHashTable`):** Without probing or chaining, anagrams like `"listen"` and `"silent"` collide at `655` and silently overwrite data.
- **Naive deletion breaking probing chains:** Setting a deleted slot to `None` breaks `get_valid_index` lookups for keys probed past it; requires **tombstones** (`05:13:37`).
- **Infinite loop on a full table:** `while True` in `get_valid_index` never terminates if `data_list` has zero `None` slots and `key` is absent (avoided in practice via **dynamic resizing** at ~50% load, `05:13:53`).

### Rebuild It From Memory (Hash Tables)
```python
def get_index(data_list, a_string):
    result = 0
    for a_character in a_string:
        result += ____
    return result % ____

def get_valid_index(data_list, key):
    idx = get_index(data_list, key)
    while True:
        kv = data_list[idx]
        if ____:
            return idx
        k, v = kv
        if ____:
            return idx
        idx += 1
        if idx == ____:
            idx = 0
```

<details>
<summary>Show Answers (Hash Tables Rebuild)</summary>

1. `ord(a_character)`
2. `len(data_list)`
3. `kv is None`
4. `k == key`
5. `len(data_list)`

</details>

### C++ Equivalent (Added by AI, not from the video)
- **Added by AI, not from the video:** `struct Entry { string key; string value; bool occupied = false; };` inside `std::vector<Entry*> table(4096, nullptr)` (while C++ STL provides `std::unordered_map<string, string>` as its built-in hash table).

---

## Glossary of Key Terms

- **Node:** An individual element in a tree storing data (`key`, optional `value`) and child references (`03:05:17`).
- **Root:** The topmost node of a tree (`03:05:17`).
- **Leaf:** A bottom-most node with no children (`03:05:34`).
- **Subtree:** A node together with all of its descendants (`03:06:27`, `03:37:05`).
- **Height:** Length of the longest path from the root node to a leaf (`03:33:03`); `log2(N + 1)` in a balanced tree (`03:11:18`).
- **Depth:** Path length / level from the root (`03:09:16`, `03:32:43`, `03:34:11`).
- **Balanced Tree:** A binary tree where left and right subtrees are balanced and `|height(left) - height(right)| <= 1` (`03:58:06`).
- **Skew (Skewed Tree):** An unbalanced tree leaning heavily in one direction (e.g., height `N` from sorted inserts), degrading operations to `O(N)` (`03:50:13`).
- **Binary Search Tree (BST):** A binary tree where every left-subtree key `< node.key` and every right-subtree key `> node.key` (`03:36:12`).
- **Tree Map:** A key-value map backed by a BST (`03:08:05`, `04:13:11`).
- **AVL Tree:** A self-balancing BST tracking each node's **balance factor** (`height(left) - height(right)`) and performing `O(1)` rotations (LL, RR, LR, RL) so inserts stay `O(log N)` (`04:23:09`).
- **B-Tree:** A multi-way (non-binary) self-balancing tree extension used in file system indexes and relational databases (`04:28:07`).
- **Pure Function:** A function whose output depends only on its arguments and mutates no external state (`04:49:23`).
- **Hash Function:** Converts a key (e.g., a string) into a numeric array index in constant time (`04:37:25`, `04:43:01`).
- **Collision:** When two distinct keys map to the same hash table index (e.g., `"listen"` and `"silent"` both map to `655`) (`05:04:18`).
- **Linear Probing:** Collision resolution that scans consecutive indices `(idx + 1) % len(data_list)` to find an empty slot or matching key (`05:04:51`).
- **Chaining (Separate Chaining):** Collision resolution storing a linked list at each array index (`05:14:25`).
- **Tombstone:** A marker placed in a deleted hash-table slot so probing searches do not stop prematurely (`05:13:37`).
- **Dynamic Resizing:** Growing (e.g., doubling at 50% capacity) or shrinking the internal list to preserve `O(1)` average performance (`05:13:53`).

---

## 10 Self-Test Questions & Answers

1. **Q:** Why was the sorted-list `UserDatabase` rejected for 100M users?  
   **A:** `insert`, `find`, and `update` take `O(N)` time (~10 seconds per lookup in the video's 100M-loop simulation), limiting throughput to ~8 users per 10s on an 8-core server.
2. **Q:** What is the maximum height of a balanced binary tree with `N` nodes, and how many steps is that for `N = 100,000,000`?  
   **A:** Height is `<= log2(N) + 1`, which is ~26-27 steps for 100M nodes.
3. **Q:** Which traversal of a BST outputs keys in sorted ascending order?  
   **A:** In-order traversal (`left -> node -> right`).
4. **Q:** Why is checking `node.left.key < node.key < node.right.key` at each node insufficient for `is_bst`?  
   **A:** A node deeper in the left subtree could still exceed an ancestor's key; `is_bst` must check `node.key > max_l` and `node.key < min_r`.
5. **Q:** What happens when you insert sorted keys `"aakash"` through `"vishal"` sequentially into a standard BST?  
   **A:** It produces a right-skewed tree of height `N` (`7`), degrading search/insert/update back to `O(N)`.
6. **Q:** How does `balance_bst` rebalance an unbalanced BST, and what is its time complexity?  
   **A:** It extracts sorted `(key, value)` pairs via `list_all` (in-order) and calls `make_balanced_bst` from the middle outward, taking `O(N)` time.
7. **Q:** Why do self-balancing AVL trees achieve `O(log N)` insertion instead of `O(N)`?  
   **A:** Each tree rotation takes `O(1)` time, and rebalancing along the insertion path needs at most `O(log N)` rotations.
8. **Q:** Why must `get_index(data_list, a_string)` divide modulo `len(data_list)` instead of `MAX_HASH_TABLE_SIZE`?  
   **A:** Using `len(data_list)` keeps `get_index` a pure, generic function that works for hash tables of any capacity without `IndexError`.
9. **Q:** Why do `"listen"` and `"silent"` collide in `BasicHashTable`?  
   **A:** `get_index` sums `ord(char)` without position weighting, so anagrams produce the exact same sum (`655`).
10. **Q:** In `ProbingHashTable`, why does `find` stop and return `None` as soon as probing encounters `None`?  
    **A:** Because `insert` always places colliding keys at the first available slot along that contiguous probe sequence; hitting `None` proves the key was never inserted (assuming no un-tombstoned deletions).

---

## VERIFY THIS List

1. **Exact Jovian notebook source code unavailable (HTTP 502):** All Python code in `01`-`04` and in these notes was reconstructed from Aakash's spoken narration and validated by running local tests; exact variable names or formatting in the original notebooks may differ slightly.
2. **Sample user full names and emails (`02:48:34` - `02:49:11`, `03:43:33`):** Transcript ASR transcribed names phonetically (`"barage"` / `"Barajas"`, `"hon"` / `"hmon"`, `"Jades"`, `"sidhant"`, `"sonak"`). Normalized to standard Jovian course spellings (`aakash`, `biraj`, `hemanth`, `jadhesh`, `siddhant`, `sonaksh`, `vishal`), and synthetic `Name` / `Email` values (`@example.com`) were filled where full strings were not read aloud (only `Siddhant Sinha`, `Siddhant U`, and `Hemanth J` / `hemanthj@example.com` were read out explicitly).
3. **`User.__init__` print message and `__repr__`/`__str__` format (`02:42:48`, `02:46:07`):** Narration stated `"printing user created"` and showed `User(...)` formatting; exact punctuation (`"User created!"` vs `"User created"`) should be checked against the notebook if it comes back online.
4. **`UserDatabase.insert` duplicate-username handling (`02:50:00`, `02:53:17`):** Duplicate usernames were listed as an edge case to test, but the spoken 4-5 line `insert` code only checked `if self.users[i].username > user.username: break` without showing duplicate rejection.
5. **`display_keys` implementation (`03:25:10` - `03:25:39`):** Narration explicitly skipped reading the code (`"we will not get into the code for this"`). The `∅` null marker and right-top/left-bottom recursive indentation are standard reconstruction.
6. **`TreeNode` method signatures (`03:34:29` - `03:35:36`):** Narration listed `height`, `size`, `traverse_in_order`, `display_keys`, `to_tuple`, `__str__`, `__repr__`, and `parse_tuple` as encapsulated inside `TreeNode`; exact implementation style (`@staticmethod` vs `@classmethod` for `parse_tuple`) is inferred.
7. **`make_balanced_bst` spoken slip (`04:05:31`):** Narrator said `"when low becomes less than high"` as the termination condition, which would terminate immediately on valid intervals; fixed to `if lo > hi: return None`.
8. **`TreeMap.__setitem__` rebalancing placement (`04:18:31`):** Narration noted that `TreeMap` rebalances right after inserting a new key (`self.root = balance_bst(self.root)`), though exact placement inside `if not node:` vs after `if/else` should be verified.
9. **Third `get_index` test string (`04:47:26`):** Narration said `"here's another one the result here is 941"` without reading the input string aloud, so that specific test case was omitted from `04_hash_tables.py`.
10. **`ProbingHashTable` and optional extensions (`05:08:29` - `05:14:43`):** In Assignment 2, `get_valid_index` and `ProbingHashTable` had `?` blanks in the starter notebook for the student to fill in; our `04_hash_tables.py` implements the completed solution described in narration.
