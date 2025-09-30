# Definition for singly linked list.
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

def get_length(head: ListNode) -> int:
    length = 0
    current = head
    while current:
        length += 1
        current = current.next
    return length

def concatenate(h1: ListNode, h2: ListNode) -> ListNode:
    # Get the lengths of both linked lists
    len1 = get_length(h1)
    len2 = get_length(h2)

    # If h1's length is less, concatenate h1 first, then h2
    if len1 < len2:
        # Traverse to the end of h1
        current = h1
        while current.next:
            current = current.next
        # Connect the end of h1 to the start of h2
        current.next = h2
        return h1
    else:
        # Traverse to the end of h2
        current = h2
        while current.next:
            current = current.next
        # Connect the end of h2 to the start of h1
        current.next = h1
        return h2
    
def print_linked_list(head):
    current = head
    while current:
        print(current.val, end = " -> ")
        current = current.next
    print("None")

# Driver Code

# Case 1
head1 = ListNode(3)
head1.next = ListNode(4)
head1.next.next = ListNode(5)
head2 = ListNode(1)
head2.next = ListNode(2)
# Concatenate the lists based on their lengths
result1 = concatenate(head1, head2)
print("Concatenated List2:")
print_linked_list(result1)

# Case 2
head3 = ListNode(4)
head3.next = ListNode(5)
head4 = ListNode(1)
head4.next = ListNode(2)
head4.next.next = ListNode(3)
# Concatenate the lists based on their lengths
result2 = concatenate(head3, head4)
print("Concatenated List1:")
print_linked_list(result2)

