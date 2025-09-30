class TwoStacks:
    def __init__(self, n):
        """Initialize the TwoStacks object with a total capacity of n."""
        self.n = n
        self.stack = [None] * n  # Single list to hold both stacks
        self.left_top = -1  # Pointer to the top of the left stack
        self.right_top = n  # Pointer to the top of the right stack (initially just after the last index)

    def push_left(self, item):
        """Push item onto the left stack."""
        if self.left_top + 1 == self.right_top:
            raise OverflowError("Left stack overflow: No space available.")
        self.left_top += 1
        self.stack[self.left_top] = item

    def push_right(self, item):
        """Push item onto the right stack."""
        if self.right_top - 1 == self.left_top:
            raise OverflowError("Right stack overflow: No space available.")
        self.right_top -= 1
        self.stack[self.right_top] = item

    def pop_left(self):
        """Pop item from the left stack."""
        if self.left_top == -1:
            raise IndexError("Left stack underflow: No items to pop.")
        item = self.stack[self.left_top]
        self.stack[self.left_top] = None  # Optional: clear the spot for clarity
        self.left_top -= 1
        return item

    def pop_right(self):
        """Pop item from the right stack."""
        if self.right_top == self.n:
            raise IndexError("Right stack underflow: No items to pop.")
        item = self.stack[self.right_top]
        self.stack[self.right_top] = None  # Optional: clear the spot for clarity
        self.right_top += 1
        return item

    def len_left(self):
        """Return the number of items in the left stack."""
        return self.left_top + 1

    def len_right(self):
        """Return the number of items in the right stack."""
        return self.n - self.right_top

    def transfer_to_left(self, n):
        """Transfer n items from the right stack to the left stack."""
        if n > self.len_right():
            raise IndexError("Not enough items in the right stack to transfer.")
        for _ in range(n):
            item = self.pop_right()
            self.push_left(item)

    def transfer_to_right(self, n):
        """Transfer n items from the left stack to the right stack."""
        if n > self.len_left():
            raise IndexError("Not enough items in the left stack to transfer.")
        for _ in range(n):
            item = self.pop_left()
            self.push_right(item)


# Driver Code to demonstrate functionality
if __name__ == "__main__":
    # Initialize the TwoStacks object with a total capacity of 10 items
    stacks = TwoStacks(10)

    # Push items onto both stacks
    stacks.push_left(1)
    stacks.push_left(2)
    stacks.push_left(3)
    stacks.push_right(9)
    stacks.push_right(8)
    stacks.push_right(7)

    print("Left Stack Length:", stacks.len_left())  # Should output 3
    print("Right Stack Length:", stacks.len_right())  # Should output 3

    # Pop items from both stacks
    print("Popped from left stack:", stacks.pop_left())  # Should output 3
    print("Popped from right stack:", stacks.pop_right())  # Should output 7

    # Transfer items between stacks
    stacks.transfer_to_left(2)  # Transfer 2 items from right stack to left stack
    print("Left Stack Length after transfer:", stacks.len_left())  # Should output 5
    print("Right Stack Length after transfer:", stacks.len_right())  # Should output 1

    # Transfer items from left to right stack
    stacks.transfer_to_right(2)
    print("Left Stack Length after second transfer:", stacks.len_left())  # Should output 3
    print("Right Stack Length after second transfer:", stacks.len_right())  # Should output 3
