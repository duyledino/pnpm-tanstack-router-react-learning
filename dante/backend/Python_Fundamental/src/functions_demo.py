def run_functions_demo():
    print("\n--- Python Fundamental: Functions ---")

    # Basic function definition
    def greet(name):
        return f"Hello, {name}!"

    # Function with default argument
    def increment(number, by=1):
        return number + by

    # 1. *args (Variable Positional Arguments)
    # Allows passing any number of values; 'args' becomes a tuple.
    def sum_all(*args):
        return sum(args)

    # Function with keyword arguments
    def describe_person(name, **kwargs):
        print(f"Name: {name}")
        for key, value in kwargs.items():
            print(f"  {key.capitalize()}: {value}")

    print(f"Basic Greeting: {greet('Dante')}")
    print(f"Default Argument (10 + 1): {increment(10)}")
    print(f"Optional Argument (10 + 5): {increment(10, 5)}")
    print(f"Variable arguments (summing 1, 2, 3, 4, 5): {sum_all(1, 2, 3, 4, 5)}")

    print("\n--- Describing Person with Keyword Arguments ---")
    describe_person("Alex", age=25, hobby="Coding", city="San Francisco")

if __name__ == "__main__":
    run_functions_demo()
