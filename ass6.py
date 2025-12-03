from typing import Optional, Iterable, List, Iterator

class Node:
    def __init__(self, data: int):
        self.data: int = data
        self.next: Optional["Node"] = None

    def __repr__(self) -> str:
        return f"Node({self.data})"


class LinkedList:
    def __init__(self, iterable: Optional[Iterable[int]] = None):
        self.head: Optional[Node] = None
        if iterable:
            for value in iterable:
                self.insert_at_end(value)

    # i. Insert at beginning
    def insert_at_beginning(self, data: int) -> None:
        node = Node(data)
        node.next = self.head
        self.head = node

    # ii. Insert at end
    def insert_at_end(self, data: int) -> None:
        node = Node(data)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node

    # iii. Delete a node by key. Returns True if deleted, False if not found
    def delete_node(self, key: int) -> bool:
        current = self.head
        prev = None

        while current:
            if current.data == key:
                if prev is None:
                    # Deleting head
                    self.head = current.next
                else:
                    prev.next = current.next
                return True
            prev = current
            current = current.next

        return False  # Key not found

    # iv. Display the linked list (string representation)
    def __str__(self) -> str:
        return " → ".join(str(x) for x in self.to_list()) + " → None"

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"

    # Additional helpers
    def to_list(self) -> List[int]:
        out: List[int] = []
        current = self.head
        while current:
            out.append(current.data)
            current = current.next
        return out

    def size(self) -> int:
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def __iter__(self) -> Iterator[int]:
        current = self.head
        while current:
            yield current.data
            current = current.next
