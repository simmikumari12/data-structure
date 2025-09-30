# Definition for doubly linked list node
class DoublyListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val  # Node's value
        self.next = next  # Pointer to the next node
        self.prev = prev  # Pointer to the previous node

# Function to find the length of the doubly linked list from a given node
def findLength(doublyNode: DoublyListNode) -> int: # approach 1
    # Start from the given node and traverse forward
    current = doublyNode
    forward_count = 0
    while current:
        forward_count += 1
        current = current.next
    
    # Now, we know how many nodes are in the forward direction.
    # Traverse backward from the given node to confirm the total length.
    backward_count = 0
    current = doublyNode
    while current:
        backward_count += 1
        current = current.prev

    # Since we counted the node twice, subtract 1 from the sum.
    return forward_count + backward_count - 1

# Helper function to print the doubly linked list from the head
def print_doubly_linked_list(head: DoublyListNode):
    current = head
    while current:
        print(f"{current.val}", end=" <=> " if current.next else "")
        current = current.next
    print()

# Driver code to demonstrate the usage of findLength function


# Create a doubly linked list

a = DoublyListNode(10)
b = DoublyListNode(20)
c = DoublyListNode(30)
d = DoublyListNode(40)
e = DoublyListNode(50)

a.next = b
b.next = c
c.next = d
d.next = e
b.prev = a
c.prev = b
d.prev = c
e.prev = d

print("Doubly Linked List:")
print_doubly_linked_list(a)

# Find the length of the doubly linked list starting from the first node
length = findLength(a)

print(f"Length of the doubly linked list is: {length}")


# Doubly Linked List:
# 10 <=> 20 <=> 30 <=> 40 <=> 50
# Length of the doubly linked list is: 5

"""
Can you determine the length without visiting any node more than once?
   Yes, you can determine the length of a doubly linked list from any given node without
   visiting any node more than once.
   This can be done using pointer

   """

# Function to find the length of the doubly linked list from any node without visiting more than once
def findLength(doublyNode: DoublyListNode) -> int: # approach 2
    count = 1  # Start from the given node

    # One pointer goes forward, one goes backward
    forward = doublyNode.next
    backward = doublyNode.prev

    while forward or backward:
        if forward:
            count += 1
            forward = forward.next
        if backward:
            count += 1
            backward = backward.prev

    return count



