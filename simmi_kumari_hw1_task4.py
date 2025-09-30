# Node class represents each process in the circular linked list
class Node:
    def __init__(self, pid, burst_time):
        self.pid = pid # Process ID
        self.burst_time = burst_time # Remaining CPU burst time
        self.next = None # Pointer to the next node (process)

# Circular Linked List to manage processes for Round Robin scheduling
class CircularLinkedList:
    def __init__(self):
        self.head = None # Start of the circular linked list

    # Append a new process to the circular list
    def append(self, pid, burst_time):
        new_node = Node(pid, burst_time)
        # If list is empty, initialize the new node to point to itself
        if not self.head:
            self.head = new_node
            new_node.next = self.head  # Circular link
        else:
            # Otherwise, traverse to the last node and link it back to head
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = new_node
            new_node.next = self.head
    # Remove a process (node) from the list using its previous node
    def remove(self, node_to_remove, prev_node):
        if self.head == self.head.next:
            # Only one node
            self.head = None
        elif node_to_remove == self.head:
            # Removing head
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = self.head.next
            self.head = self.head.next
        else:
            prev_node.next = node_to_remove.next
    # Display all processes and their remaining burst times
    def display(self):
        if not self.head:
            print("No processes in the list.")
            return

        temp = self.head
        print("Processes in the list:")
        while True:
            print(f"Process {temp.pid}: Remaining Burst Time = {temp.burst_time}")
            temp = temp.next
            if temp == self.head:
                break
    
    # Check if the list is empty (i.e., all processes are completed)
    def is_empty(self):
        return self.head is None

# Round Robin Scheduler function 
def round_robin_schedule(process_list, quantum_time):
    # Initialize circular linked list with the given process list
    cll = CircularLinkedList()
    for pid, bt in process_list:
        cll.append(pid, bt)

    cll.display()
    # Display initial list of processes
    print("\nStarting Round Robin Scheduling:")

    time = 0  # Tracks total elapsed time
    current = cll.head  # Start with the head node
    prev = None # Previous node for deletion purposes

    # Continue until all processes are completed
    while not cll.is_empty():
        if current.burst_time <= quantum_time:
            # Process can complete in this quantum
            time += current.burst_time
            print(f"Time: {time - current.burst_time}, Processing PID: {current.pid}")
            print(f"Process {current.pid} completed.")
            next_node = current.next
            cll.remove(current, prev)
            if cll.is_empty():
                break
            current = next_node
        else:
            # Process needs more time, reduce its burst time
            print(f"Time: {time}, Processing PID: {current.pid}")
            current.burst_time -= quantum_time
            print(f"Process {current.pid} now has {current.burst_time} units remaining.")
            time += quantum_time
            prev = current
            current = current.next

    # After all processes are done
    print(f"All processes completed.")

processes = [(1, 10), (2, 5), (3, 8)]
quantum_time = 4
round_robin_schedule(processes, quantum_time)


    

