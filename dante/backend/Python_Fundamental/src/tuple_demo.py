def run_tuple_demo():
    print("\n--- Python Fundamental: Tuples ---")

    # Creating a tuple
    p_tuple = (1, "Apples", 3.14)
    print(f"Tuple (1, 'Apples', 3.14): {p_tuple}")

    # Accessing elements (0-indexed)
    print(f"  First element: {p_tuple[0]}")
    print(f"  Last element: {p_tuple[-1]}")

    # Immutable nature: Tuples cannot be changed after creation
    try:
        # p_tuple[0] = 2  # This will raise an error
        print("  Notice: Tuples are immutable. Modification (p_tuple[0] = ...) will fail.")
    except TypeError as e:
        print(f"  Error example: {e}")

    # Tuple Packing and Unpacking
    print("\nTuple Unpacking:")
    name, age, city = ("Dante", 25, "San Francisco")
    print(f"  Name: {name}, Age: {age}, City: {city}")

    # Useful common use cases: Returning multiple values from a function
    def return_multiple():
        return "Success", 200

    status, code = return_multiple()
    print(f"  Multiple return values using tuples: {status} ({code})")

if __name__ == "__main__":
    run_tuple_demo()
