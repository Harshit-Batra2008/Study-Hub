"""
CampusX DSA using Python (Video 2, Part 2: Linked Lists, 02:49:52 - 05:06:27)
Exact code extracted from Linked_List.md (Cells 1-13) and practice problems
from the video transcript, with bugs flagged explicitly.
"""


# =============================================================================
# PART 1: Manual Node Creation and Linking (Linked_List.md Cells 1-6)
# =============================================================================

class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


# =============================================================================
# PART 2: LinkedList Class (Exact code from Linked_List.md Cell 8)
# =============================================================================

class LinkedList:

    def __init__(self):
        # Empty Linked List
        self.head = None
        # no of nodes in the LL
        self.n = 0

    def __len__(self):
        return self.n

    def insert_head(self, value):
        # new node
        new_node = Node(value)

        # create connection
        new_node.next = self.head

        # reassign head
        self.head = new_node

        # increment n
        self.n = self.n + 1

    def __str__(self):
        curr = self.head
        result = ''

        while curr != None:
            result = result + str(curr.data) + '->'
            curr = curr.next

        return result[:-2]

    def append(self, value):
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

    def insert_after(self, after, value):
        # NOTE: new_node is allocated even if `after` is not found in the list.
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

    def delete_head(self):
        if self.head == None:
            # empty
            return 'Empty LL'

        self.head = self.head.next
        self.n = self.n - 1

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

    def remove(self, value):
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

        # 2 cases item mil gaya
        # item nai mila
        if curr.next == None:
            # item nai mila
            return 'Not Found'
        else:
            curr.next = curr.next.next
            self.n = self.n - 1

    def search(self, item):
        curr = self.head
        pos = 0

        while curr != None:
            if curr.data == item:
                return pos
            curr = curr.next
            pos = pos + 1

        return 'Not Found'

    def __getitem__(self, index):
        curr = self.head
        pos = 0

        while curr != None:
            if pos == index:
                return curr.data
            curr = curr.next
            pos = pos + 1

        # BUG IN ORIGINAL REPO CODE:
        # Returning the string 'IndexError' instead of `raise IndexError` breaks
        # Python iteration (`for x in L:`), because Python's sequence protocol
        # keeps calling __getitem__(0), __getitem__(1), ... until IndexError
        # is raised. Negative indices (e.g., L[-1]) also return 'IndexError'.
        return 'IndexError'


# =============================================================================
# PART 3: Practice Problems & Recursion MCQ from Video Transcript
# =============================================================================

class PracticeLinkedList(LinkedList):
    """Subclass adding the 4 practice problems covered in the video transcript."""

    def replace_max(self, value):
        """
        [04:34:24] Replace the maximum node's data with `value`.
        BUG IN VIDEO CODE: If the list is empty (self.head is None), `max_node`
        remains None and `max_node.data = value` raises AttributeError.
        Note: Video uses variable name `max`, which shadows built-in `max()`.
        """
        temp = self.head
        max_node = temp

        while temp != None:
            if temp.data > max_node.data:
                max_node = temp
            temp = temp.next

        max_node.data = value

    def sum_odd_nodes(self):
        """
        [04:39:12] Sum data of all nodes at odd 0-based indices (1, 3, 5, ...).
        Video prints `result`; returning it as well keeps it testable.
        """
        temp = self.head
        counter = 0
        result = 0

        while temp != None:
            if counter % 2 != 0:
                result = result + temp.data
            counter += 1
            temp = temp.next

        print(result)
        return result

    def reverse(self):
        """
        [04:42:27] In-place reversal using 3 pointers (prev_node, curr_node, next_node).
        """
        prev_node = None
        curr_node = self.head

        while curr_node != None:
            next_node = curr_node.next
            curr_node.next = prev_node
            prev_node = curr_node
            curr_node = next_node

        self.head = prev_node

    def change_sentence(self):
        """
        [04:53:32] String pattern problem (reconstructed from transcript):
        - Single '*' or '/' -> replace with single space ' '.
        - Double consecutive '*' or '/' -> replace first with ' ', skip second,
          and convert the next character to uppercase.
        BUGS IN VIDEO CODE:
        1. Crashes with AttributeError if '*' or '/' is the last node (temp.next is None).
        2. Crashes if two markers appear at the end (temp.next.next is None).
        3. Does not decrement `self.n` when bypassing `temp.next`, leaving len(L) stale.
        """
        temp = self.head

        while temp != None:
            if temp.data == '*' or temp.data == '/':
                temp.data = ' '
                if temp.next.data == '*' or temp.next.data == '/':
                    temp.next.next.data = temp.next.next.data.upper()
                    temp.next = temp.next.next
            temp = temp.next


def mcq_fun(head):
    """
    [04:28:40] Recursion MCQ reconstructed from transcript walkthrough.
    BUG: Raises AttributeError if passed head=None (empty list).
    """
    if head.next != None:
        print(head.data, end=' ')
        mcq_fun(head.next)
        print(head.data, end=' ')


# =============================================================================
# PART 4: Runnable Verification Block
# =============================================================================

if __name__ == "__main__":
    print("--- 1. Manual Nodes (Cells 1-6) ---")
    a = Node(1)
    b = Node(2)
    c = Node(3)
    a.next = b
    b.next = c
    assert c.data == 3
    assert c.next is None
    print("c.data =", c.data, "| c.next =", c.next)

    print("\n--- 2. Repo Notebook Cell 10 Execution (Fresh List) ---")
    # Note: Linked_List.md Cell 11 printed '4->4->1->2->3->2->3' due to out-of-order
    # notebook execution; on a fresh list, Cell 10 produces '4->2->3'.
    L = LinkedList()
    L.insert_head(1)
    L.append(2)
    L.append(3)
    L.delete_head()
    L.insert_head(4)
    print("Fresh Cell 10 result:", L)
    assert str(L) == "4->2->3"
    assert len(L) == 3

    print("\n--- 3. Core LinkedList Operations ---")
    assert L.insert_after(2, 20) is None
    assert str(L) == "4->2->20->3"
    assert L.insert_after(999, 100) == "Item not found"
    assert L.search(20) == 2
    assert L.search(999) == "Not Found"
    assert L[2] == 20
    assert L[99] == "IndexError"  # Repo bug: returns string instead of raising IndexError

    assert L.remove(20) is None
    assert str(L) == "4->2->3"
    assert L.remove(4) is None
    assert str(L) == "2->3"
    assert L.remove(999) == "Not Found"

    L.pop()
    assert str(L) == "2"
    L.pop()  # single-node pop delegates to delete_head
    assert str(L) == ""
    assert L.pop() == "Empty LL"
    assert L.delete_head() == "Empty LL"
    assert L.remove(1) == "Empty LL"
    print("All core LinkedList assertions passed.")

    print("\n--- 4. Practice Problem 1: replace_max ---")
    P1 = PracticeLinkedList()
    for val in [6, 5, 4, 7]:
        P1.append(val)
    P1.replace_max(17)
    print("replace_max(17) on 6->5->4->7:", P1)
    assert str(P1) == "6->5->4->17"

    # Demonstrate empty-list bug in replace_max
    P_empty = PracticeLinkedList()
    try:
        P_empty.replace_max(10)
    except AttributeError as exc:
        print("Confirmed empty-list bug in replace_max:", exc)

    print("\n--- 5. Practice Problem 2: sum_odd_nodes ---")
    P2 = PracticeLinkedList()
    for val in [3, 5, 6, 8, 9]:
        P2.append(val)
    print("List:", P2, "| sum_odd_nodes output:", end=" ")
    odd_sum = P2.sum_odd_nodes()
    assert odd_sum == 13  # index 1 (5) + index 3 (8) = 13

    print("\n--- 6. Practice Problem 3: reverse (in-place) ---")
    P3 = PracticeLinkedList()
    for val in [2, 4, 6, 8]:
        P3.append(val)
    P3.reverse()
    print("Reversed 2->4->6->8:", P3)
    assert str(P3) == "8->6->4->2"
    P3.clear()
    P3.reverse()  # safe on empty list
    assert str(P3) == ""
    P3.append(42)
    P3.reverse()  # safe on single-node list
    assert str(P3) == "42"

    print("\n--- 7. Practice Problem 4: change_sentence ---")
    P4 = PracticeLinkedList()
    # Reconstructed sentence using '*' and '/' markers
    for ch in "The*sky*is//blue":
        P4.append(ch)
    P4.change_sentence()
    out_chars = []
    curr = P4.head
    while curr != None:
        out_chars.append(curr.data)
        curr = curr.next
    sentence = "".join(out_chars)
    print("change_sentence output:", repr(sentence))
    assert sentence == "The sky is Blue"
    # Note bug: len(P4) stayed 16 instead of 15 because self.n was not decremented
    print("Stale len(P4) bug after '//' skip:", len(P4), "(actual nodes: 15)")

    print("\n--- 8. Recursion MCQ (mcq_fun) ---")
    P5 = PracticeLinkedList()
    for val in [1, 2, 3, 4, 5]:
        P5.append(val)
    print("mcq_fun(1->2->3->4->5) output:", end=" ")
    mcq_fun(P5.head)
    print()
