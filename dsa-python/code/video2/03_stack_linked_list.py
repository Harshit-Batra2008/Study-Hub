"""Stack using Linked List and Stack problem solutions from CampusX Video 2 (Part 3)."""


class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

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


def reverse_string(string):
    s = Stack()
    for i in string:
        s.push(i)

    res = ""
    while not s.is_empty():
        res = res + s.pop()

    print(res)


def text_editor(text, pattern):
    # Repo note: assumes valid undo/redo sequence; popping an empty stack
    # would return "Stack Empty" and push that string onto the other stack.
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


def brackets(expr):
    s = Stack()

    for i in expr:
        if i == "(":
            s.push(i)
        elif i == ")":
            if s.peek() == "(":
                s.pop()
            else:
                print("Imbalanced")
                return

    if s.is_empty():
        print("Balanced")
    else:
        print("Imbalanced")


def check_balanced_parenthesis(s):
    # Repo note: originally placed in queue_LL_implemetation.ipynb without Stack defined.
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


def celebrity(L):
    # Repo note: while s.size() >= 2 calls O(n) size() each step, making total O(n^2)
    # unless Stack caches size in O(1).
    s = Stack()

    for i in range(len(L)):
        s.push(i)

    while s.size() >= 2:
        i = s.pop()
        j = s.pop()

        if L[i][j] == 0:
            # j is not a celebrity
            s.push(i)
        else:
            # i is not a celebrity
            s.push(j)

    cel = s.pop()

    for i in range(len(L)):
        if i != cel:
            if L[i][cel] != 1 or L[cel][i] != 0:
                print("No celebrity")
                return
    print("Celebrity is", cel)


if __name__ == "__main__":
    print("--- Stack (Linked List) ---")
    s = Stack()
    print("is_empty:", s.is_empty())
    print("pop on empty:", s.pop())
    s.push(3)
    s.push(4)
    s.push(5)
    print("traverse:", end=" ")
    s.traverse()
    print()
    print("size:", s.size())
    print("peek:", s.peek())
    print("pop:", s.pop())
    print("peek after pop:", s.peek())

    print("\n--- reverse_string ---")
    reverse_string("Haldia")

    print("\n--- text_editor ---")
    text_editor("Hello", "uurruuuur")

    print("\n--- brackets ---")
    brackets("(a+b)")
    brackets("((a+b)")

    print("\n--- check_balanced_parenthesis ---")
    print("{[(a+b) + (c+d)]} ->", check_balanced_parenthesis("{[(a+b) + (c+d)]}"))
    print("{[(a+b)] ->", check_balanced_parenthesis("{[(a+b)]"))

    print("\n--- celebrity ---")
    L_no_cel = [
        [0, 1, 0, 0],
        [0, 0, 1, 1],
        [1, 0, 0, 1],
        [0, 0, 0, 0],
    ]
    celebrity(L_no_cel)

    L_cel_2 = [
        [0, 0, 1, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 0, 1, 0],
    ]
    celebrity(L_cel_2)
