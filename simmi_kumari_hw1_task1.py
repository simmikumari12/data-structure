def nextGreaterElements(arr):
    # Initialize an empty stack
    stack = []
    # Initialize the result array with -1 (default value)
    result = [-1] * len(arr)
    
    # Traverse the array from left to right
    for i in range(len(arr)):
        # While stack is not empty and the current element is greater than the element in stack
        while stack and arr[stack[-1]] < arr[i]:
            # Pop the stack and update the result for that element
            idx = stack.pop()
            result[idx] = arr[i]
        
        # Push the index of the current element onto the stack
        stack.append(i)
    
    # Return the result array
    return result

# Test the function with the given input
arr = [2, 1, 4, 3]
print(nextGreaterElements(arr))
