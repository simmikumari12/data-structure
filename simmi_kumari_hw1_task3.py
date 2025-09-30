class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def insertSortedCircularList(head, insertVal):
    # Case 1: If the list is empty, create a new node that points to itself.
    if not head:
        new_node = Node(insertVal)
        new_node.next = new_node  # Points to itself
        return new_node
    
    current = head
    while True:
        # Case 2: If insertVal can be inserted between current and current.next
        if current.val <= insertVal <= current.next.val:
            break
        # Case 3: If insertVal is the largest or the smallest, handle the circular wrap
        elif current.val > current.next.val:
            # We are at the point where the list wraps (max -> min)
            if insertVal >= current.val or insertVal <= current.next.val:
                break
        
        current = current.next
        
        # If we've circled back to the head, it means we tried all cases
        if current == head:
            break

    # Create the new node
    new_node = Node(insertVal)
    new_node.next = current.next
    current.next = new_node
    
    return head

head = Node(3)
node1 = Node(4)
node2 = Node(1)
head.next = node1
node1.next = node2
node2.next = head

insertVal = 2
head = insertSortedCircularList(head, insertVal)

# Printing the list after insertion
current = head
for _ in range(4):  # Since there are 4 nodes now
    print(current.val, end=" -> ")
    current = current.next
