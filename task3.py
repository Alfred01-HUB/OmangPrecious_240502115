class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    # Insert at end
    def insert_at_end(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = node

    # Delete by value
    def delete_node(self, key):
        current = self.head
        prev = None

        # If the key is at the head
        if current and current.data == key:
            self.head = current.next
            return

        while current and current.data != key:
            prev = current
            current = current.next

        if not current:
            return  # Not found

        prev.next = current.next

    # Display
    def display_list(self):
        current = self.head
        while current:
            print(current.data, end=" → ")
            current = current.next
        print("None")


# -------------------------------
# Test the LinkedList
ll = LinkedList()

ll.insert_at_beginning(30)
ll.insert_at_beginning(20)
ll.insert_at_end(40)
ll.insert_at_end(50)
ll.insert_at_beginning(10)

print("Linked List after insertions:")
ll.display_list()

ll.delete_node(20)
print("Linked List after deleting 20:")
ll.display_list()
