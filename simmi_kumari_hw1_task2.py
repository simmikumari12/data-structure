def browser_navigation():
    # Initialize the backward and forward stacks
    back_stack = []
    forward_stack = []
    
    current_page = None  # There is no page when we start
    
    while True:
        # Read the command
        command = input().strip()
        
        # Handle the commands
        if command.startswith("VISIT "):
            # Extract the URL and make it the current page
            url = command.split(" ", 1)[1]
            if current_page is not None:
                back_stack.append(current_page)  # Save the current page to back_stack
            current_page = url
            forward_stack.clear()  # Clear the forward stack because we can't go forward from here
            print(current_page)
        
        elif command == "BACK":
            if back_stack:
                forward_stack.append(current_page)  # Push current page to forward stack
                current_page = back_stack.pop()  # Pop from back_stack and make it the current page
                print(current_page)
            else:
                print("Ignored")
        
        elif command == "FORWARD":
            if forward_stack:
                back_stack.append(current_page)  # Push current page to back_stack
                current_page = forward_stack.pop()  # Pop from forward_stack and make it the current page
                print(current_page)
            else:
                print("Ignored")
        
        elif command == "QUIT":
            break
        
        else:
            # Handle invalid or unrecognized commands
            print("Ignored")

# Call the function to run the browser navigation simulation
browser_navigation()
