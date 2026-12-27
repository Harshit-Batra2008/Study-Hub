"""
Reconstructed from narration (verify) - Jovian notebook returned HTTP 502.
Video 1 (freeCodeCamp / Jovian DSA in Python by Aakash N S, video ID: pkYVOmU3MgA)
Section: Lesson 2 - Binary Trees, Tuple Parsing, Traversals, Height, Size, Encapsulation
Timestamps: 03:14:00 - 03:36:12 (t=11640 - t=12972)
"""


class TreeNode:
    """Node in a binary tree storing a key and left/right child references."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

    def height(self):
        if self is None:
            return 0
        return 1 + max(
            TreeNode.height(self.left) if self.left else 0,
            TreeNode.height(self.right) if self.right else 0,
        )

    def size(self):
        if self is None:
            return 0
        return (
            1
            + (TreeNode.size(self.left) if self.left else 0)
            + (TreeNode.size(self.right) if self.right else 0)
        )

    def traverse_in_order(self):
        return traverse_in_order(self)

    def display_keys(self, space="\t", level=0):
        display_keys(self, space=space, level=level)

    def to_tuple(self):
        return tree_to_tuple(self)

    def __str__(self):
        return f"BinaryTree <{self.to_tuple()}>"

    def __repr__(self):
        return f"BinaryTree <{self.to_tuple()}>"

    @staticmethod
    def parse_tuple(data):
        return parse_tuple(data)


def parse_tuple(data):
    """Recursively build a binary tree from a nested (left, key, right) tuple."""
    if isinstance(data, tuple) and len(data) == 3:
        node = TreeNode(data[1])
        node.left = parse_tuple(data[0])
        node.right = parse_tuple(data[2])
    elif data is None:
        node = None
    else:
        node = TreeNode(data)
    return node


def tree_to_tuple(node):
    """Recursively convert a binary tree back into a nested (left, key, right) tuple."""
    if node is None:
        return None
    if node.left is None and node.right is None:
        return node.key
    return (tree_to_tuple(node.left), node.key, tree_to_tuple(node.right))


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


def traverse_in_order(node):
    """Return keys in order: left subtree, current node, right subtree."""
    if node is None:
        return []
    return traverse_in_order(node.left) + [node.key] + traverse_in_order(node.right)


def traverse_pre_order(node):
    """Return keys in pre-order: current node, left subtree, right subtree."""
    if node is None:
        return []
    return [node.key] + traverse_pre_order(node.left) + traverse_pre_order(node.right)


def traverse_post_order(node):
    """Return keys in post-order: left subtree, right subtree, current node."""
    if node is None:
        return []
    return traverse_post_order(node.left) + traverse_post_order(node.right) + [node.key]


def tree_height(node):
    """Return the height (number of nodes on longest root-to-leaf path) of the tree."""
    if node is None:
        return 0
    return 1 + max(tree_height(node.left), tree_height(node.right))


def tree_size(node):
    """Return the total number of nodes in the tree."""
    if node is None:
        return 0
    return 1 + tree_size(node.left) + tree_size(node.right)


if __name__ == "__main__":
    tree_tuple = ((1, 3, None), 2, ((None, 3, 4), 5, (6, 7, 8)))
    tree = TreeNode.parse_tuple(tree_tuple)

    assert tree.key == 2
    assert tree.left.key == 3 and tree.right.key == 5
    assert tree.left.left.key == 1 and tree.left.right is None
    assert tree.right.left.key == 3 and tree.right.right.key == 7

    assert tree.to_tuple() == tree_tuple
    assert tree.traverse_in_order() == [1, 3, 2, 3, 4, 5, 6, 7, 8]
    assert traverse_pre_order(tree) == [2, 3, 1, 5, 3, 4, 7, 6, 8]
    assert traverse_post_order(tree) == [1, 3, 4, 3, 6, 8, 7, 5, 2]
    assert tree.height() == 4
    assert tree_height(tree) == 4
    assert tree.size() == 9
    assert tree_size(tree) == 9

    print("In-order traversal:", tree.traverse_in_order())
    print("Height:", tree.height(), "Size:", tree.size())
    print("02_binary_tree.py: ALL CHECKS PASSED")
