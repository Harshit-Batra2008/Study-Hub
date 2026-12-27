"""Stack using Fixed-Size Array simulation from CampusX Video 2 (Part 3)."""


class Stack:
    def __init__(self, size):
        self.size = size
        # BUGFIX from repo: original notebook had `self.__stack = [None] * self.size`
        # while push/pop/traverse referenced `self.stack`, raising AttributeError.
        self.stack = [None] * self.size
        self.top = -1

    def push(self, value):
        if self.top == self.size - 1:
            return "Overflow"
        else:
            self.top += 1
            self.stack[self.top] = value

    def pop(self):
        # Repo note: prints popped value and returns None instead of returning data.
        if self.top == -1:
            return "Empty"
        else:
            data = self.stack[self.top]
            self.top -= 1
            print(data)

    def traverse(self):
        for i in range(self.top + 1):
            print(self.stack[i], end=" ")


if __name__ == "__main__":
    print("--- Python list as Stack ---")
    L = [1, 2, 3, 4]
    L.append(5)
    print("after append(5):", L)
    print("pop():", L.pop())
    print("peek L[-1]:", L[-1])

    print("\n--- Fixed-Size Array Stack ---")
    s = Stack(3)
    s.push(4)
    s.push(5)
    s.push(6)
    print("push(7) when full:", s.push(7))
    print("traverse:", end=" ")
    s.traverse()
    print()

    print("pop 1:", end=" ")
    s.pop()
    print("pop 2:", end=" ")
    s.pop()
    print("pop 3:", end=" ")
    s.pop()
    print("pop 4 on empty:", s.pop())
    print("underlying array still holds:", s.stack, "with top =", s.top)

    s.push(5)
    print("traverse after push(5):", end=" ")
    s.traverse()
    print()
