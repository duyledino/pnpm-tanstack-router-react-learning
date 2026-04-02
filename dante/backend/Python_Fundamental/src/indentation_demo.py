def run_indentation_demo():
    print("\n--- Python Fundamental: Indentation ---")

    # Correct Indentation
    print("Correct Indentation:")
    if True:
        print("  This line is indented by 4 spaces.")
        print("  It's part of the 'if' block.")
    print("This line is outside the if block.")

    # Demonstrating the concept of block nesting
    print("\nNested Indentation:")
    for i in range(1):
        print(f"  Outer loop iteration: {i}")
        if True:
            print("    This is nested inside the 'for' loop and the 'if' block.")

    # Commented out example of an IndentationError for illustration
    # The following would fail:
    # if True:
    # print("Unindented block") 
    print("\nIn Python, indentation is not just for readability; it's part of the syntax.")

if __name__ == "__main__":
    run_indentation_demo()
