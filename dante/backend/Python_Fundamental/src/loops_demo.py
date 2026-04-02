def run_loops_demo():
    print("\n--- Python Fundamental: Loops ---")

    # 1. for ... in (Iterating through a list)
    fruits = ["apple", "banana", "cherry"]
    print("For ... in fruits:")
    for fruit in fruits:
        print(f"  {fruit}")

    # 2. for () - Python uses range to simulate traditional loops
    print("\nSimulating for (int i = 0; i < 5; i++) with range(5):")
    for i in range(5):
        print(f"  Iteration: {i}")

    # 3. while() loop
    print("\nWhile loop Example:")
    count = 0
    while count < 3:
        print(f"  Count: {count}")
        count += 1

    # 4. Break and continue
    print("\nBreak and Continue demonstration:")
    for num in range(1, 11):
        if num == 3:
            print("  - Skipping number 3 (continue)")
            continue
        if num == 7:
            print("  - Ending loop at number 7 (break)")
            break
        print(f"  Number: {num}")

if __name__ == "__main__":
    run_loops_demo()
