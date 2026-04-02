def run_types_demo():
    print("\n--- Python Fundamental: Types ---")

    # 1. Numeric Types
    num_int = 10
    num_float = 10.5
    num_complex = 1j
    print(f"Numeric - int: {num_int}, float: {num_float}, complex: {num_complex}")

    # 2. Sequence Types
    sequence_list = [1, 2, 3]
    sequence_range = range(5)
    print(f"Sequence - list: {sequence_list}, range: {list(sequence_range)}")

    # 2.1 Tuple Type (Immutable sequence)
    sequence_tuple = (1, 2, 3)
    print(f"Sequence - tuple: {sequence_tuple}")
    print(f"  Accessing first element: {sequence_tuple[0]}")
    # print("  Tuples are immutable: sequence_tuple[0] = 4 would raise an error.")

    # 3. Mapping Type
    mapping_dict = {"name": "Python", "version": 3.12}
    print(f"Mapping - dict: {mapping_dict}")
    
    # 4. Boolean Type
    is_python_fun = True
    is_coffee_cold = False
    print(f"Boolean - True: {is_python_fun}, False: {is_coffee_cold}")

    # 5. Binary Types
    bin_bytes = b"Hello"
    bin_bytearray = bytearray(5)
    bin_memoryview = memoryview(bin_bytes)
    print(f"Binary - bytes: {bin_bytes}, bytearray: {bin_bytearray}, memoryview: {bin_memoryview}")

if __name__ == "__main__":
    run_types_demo()
