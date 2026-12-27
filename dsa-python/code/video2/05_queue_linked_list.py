"""Queue using Linked List and Queue using Two Stacks from CampusX Video 2 (Part 3)."""


class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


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

    def dequeue(self):
        # Repo note: does not return dequeued data, and does not reset self.rear to None
        # when the last element is removed (leaving self.rear pointing to the old Node).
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


class Stack:
    """Minimal LL Stack included so Queue-using-2-stacks runs standalone."""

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


a = Stack()
b = Stack()


def enqueue_stack(value):
    a.push(value)


def dequeue_stack():
    # Repo note: missing `return` before `b.pop()`, so non-empty dequeue returns None.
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


if __name__ == "__main__":
    print("--- Queue (Linked List) ---")
    q = Queue()
    print("dequeue on empty:", q.dequeue())
    q.enqueue(3)
    q.enqueue(4)
    q.enqueue(5)
    q.enqueue(7)
    print("traverse:", end=" ")
    q.traverse()
    print()
    q.dequeue()
    q.enqueue(8)
    print("is_empty:", q.is_empty())
    print("front_item:", q.front_item())
    print("rear_item:", q.rear_item())
    print("traverse:", end=" ")
    q.traverse()
    print()

    # Drain queue to observe dangling rear pointer bug in original repo code
    q.dequeue()
    q.dequeue()
    q.dequeue()
    q.dequeue()
    print("after draining - is_empty:", q.is_empty(), "| rear_item():", q.rear_item())
    print("dangling q.rear.data:", q.rear.data if q.rear else None)

    print("\n--- Queue using Two Stacks ---")
    dequeue_stack()
    enqueue_stack(10)
    enqueue_stack(20)
    enqueue_stack(30)
    print("dequeue_stack() return value:", dequeue_stack())
    print("next front in stack b:", b.top.data if b.top else None)
    dequeue_stack()
    dequeue_stack()
    dequeue_stack()
