from src.types_demo import run_types_demo
from src.tuple_demo import run_tuple_demo
from src.functions_demo import run_functions_demo
from src.conditionals_demo import run_conditionals_demo
from src.indentation_demo import run_indentation_demo
from src.loops_demo import run_loops_demo
from src.classes_demo import run_classes_demo

def main():
    print("=========================================")
    print("Welcome to the Python Fundamentals Demo!")
    print("=========================================")

    run_types_demo()
    run_tuple_demo()
    run_functions_demo()
    run_conditionals_demo()
    run_indentation_demo()
    run_loops_demo()
    run_classes_demo()

    print("\n=========================================")
    print("Python Fundamentals Demo Completed!")
    print("=========================================")

if __name__ == "__main__":
    main()
