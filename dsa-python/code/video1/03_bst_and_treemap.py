"""
Reconstructed from narration (verify) - Jovian notebook returned HTTP 502.
Video 1 (freeCodeCamp / Jovian DSA in Python by Aakash N S, video ID: pkYVOmU3MgA)
Section: Lesson 2 - Binary Search Trees, Balancing, and TreeMap
Timestamps: 03:36:12 - 04:22:37 (t=12972 - t=15757)
"""


def remove_none(nums):
    """Filter out None values from a list before calling min/max."""
    return [x for x in nums if x is not None]


def is_bst(node):
    """Check if a binary tree is a valid BST; return (is_bst, min_key, max_key)."""
    if node is None:
        return True, None, None

    is_bst_l, min_l, max_l = is_bst(node.left)
    is_bst_r, min_r, max_r = is_bst(node.right)

    is_bst_node = (
        is_bst_l
        and is_bst_r
        and (max_l is None or node.key > max_l)
        and (min_r is None or node.key < min_r)
    )

    min_key = min(remove_none([min_l, node.key, min_r]))
    max_key = max(remove_none([max_l, node.key, max_r]))

    return is_bst_node, min_key, max_key


class BSTNode:
    """Node in a Binary Search Tree storing key, value, left, right, and parent."""

    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None


def display_keys(node, space="\t", level=0):
    """Print tree keys rotated 90 degrees counter-clockwise (right subtree on top)."""
    if node is None:
        print(space * level + "∅")
        return
    if node.left is None and node.right is None:
        print(space * level + str(node.key))
        return
    display_keys(node.right, space, level + 1)
    print(space * level + str(node.key))
    display_keys(node.left, space, level + 1)


def tree_size(node):
    """Return the total number of nodes in the tree."""
    if node is None:
        return 0
    return 1 + tree_size(node.left) + tree_size(node.right)


def insert(node, key, value):
    """Insert a key-value pair into the BST and return the root node."""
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
    """Find and return the BSTNode matching key, or None if not present."""
    if node is None:
        return None
    if key == node.key:
        return node
    if key < node.key:
        return find(node.left, key)
    if key > node.key:
        return find(node.right, key)


def update(node, key, value):
    """Update the value stored at key if the key exists in the BST."""
    target = find(node, key)
    if target is not None:
        target.value = value


def list_all(node):
    """Return all (key, value) pairs sorted by key via in-order traversal."""
    if node is None:
        return []
    return list_all(node.left) + [(node.key, node.value)] + list_all(node.right)


def is_balanced(node):
    """Return (is_balanced, height) where balance means |h_left - h_right| <= 1."""
    if node is None:
        return True, 0
    balanced_l, height_l = is_balanced(node.left)
    balanced_r, height_r = is_balanced(node.right)
    balanced = balanced_l and balanced_r and abs(height_l - height_r) <= 1
    height = 1 + max(height_l, height_r)
    return balanced, height


def make_balanced_bst(data, lo=0, hi=None, parent=None):
    """Build a balanced BST from a sorted list of (key, value) pairs."""
    if hi is None:
        hi = len(data) - 1
    # Note: narration at 04:05:31 said 'low becomes less than high',
    # but the actual terminating condition is lo > hi.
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
    """Rebalance an arbitrary BST by extracting sorted pairs and rebuilding."""
    return make_balanced_bst(list_all(node))


class TreeMap:
    """Dictionary-like map backed by a balanced Binary Search Tree."""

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

    def display(self):
        return display_keys(self.root)


if __name__ == "__main__":
    # Verify is_bst on valid and invalid trees
    valid_root = None
    for uname in ["jadhesh", "biraj", "sonaksh", "aakash", "hemanth", "siddhant", "vishal"]:
        valid_root = insert(valid_root, uname, {"username": uname})
    assert is_bst(valid_root) == (True, "aakash", "vishal")
    assert is_balanced(valid_root) == (True, 3)

    invalid_root = BSTNode(2)
    invalid_root.left = BSTNode(3)
    assert is_bst(invalid_root)[0] is False

    # Skewed insertion -> rebalance
    skewed = None
    for uname in ["aakash", "biraj", "hemanth", "jadhesh", "siddhant", "sonaksh", "vishal"]:
        skewed = insert(skewed, uname, uname.upper())
    assert is_balanced(skewed) == (False, 7)

    balanced = balance_bst(skewed)
    assert is_balanced(balanced) == (True, 3)
    assert balanced.key == "jadhesh"

    # TreeMap interface
    treemap = TreeMap()
    assert len(treemap) == 0
    treemap["aakash"] = "Aakash Rai"
    treemap["jadhesh"] = "Jadhesh Verma"
    treemap["sonaksh"] = "Sonaksh Kumar"
    treemap["biraj"] = "Biraj Das"
    treemap["hemanth"] = "Hemanth Jain"
    treemap["siddhant"] = "Siddhant Sinha"
    treemap["vishal"] = "Vishal Goel"

    assert len(treemap) == 7
    assert treemap["jadhesh"] == "Jadhesh Verma"
    assert treemap["tanya"] is None

    treemap["hemanth"] = "Hemanth J"
    assert treemap["hemanth"] == "Hemanth J"

    keys_in_order = [k for k, _ in treemap]
    assert keys_in_order == [
        "aakash",
        "biraj",
        "hemanth",
        "jadhesh",
        "siddhant",
        "sonaksh",
        "vishal",
    ]
    assert is_balanced(treemap.root) == (True, 3)

    print("TreeMap keys in order:", keys_in_order)
    print("03_bst_and_treemap.py: ALL CHECKS PASSED")
