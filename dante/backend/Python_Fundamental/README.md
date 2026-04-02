# Python Fundamentals Demo

This project provides a foundational overview of Python programming, structured for a demonstration or presentation.

## Topics Covered

- **Types**: Numeric (int, float, complex), Sequence (list, range), Mapping (dict), Boolean, Binary, and Tuple (explicitly included).
- **Tuples**: Specifics of immutability, packing, and unpacking.
- **Functions**: Definition, reusability, arguments (default, variable, keyword).
- **Conditionals**: `if`, `elif`, `else`, and the modern `match` case.
- **Indentation**: The significance of whitespace in Python syntax.
- **Loops**: `for ... in`, `range()` based loops, and `while` loops.
- **Classes & Objects**: Basic OOP structure, constructors (`__init__`), and instance methods.

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed on your system.

## How to Run

To run the complete demonstration:

```bash
uv run main.py
```

### Running Individual Demos

You can also run specific topics:

```bash
uv run src/types_demo.py
uv run src/tuple_demo.py
uv run src/functions_demo.py
uv run src/conditionals_demo.py
uv run src/indentation_demo.py
uv run src/loops_demo.py
uv run src/classes_demo.py
```

## Project Structure

- `main.py`: Entry point that executes all demonstrations.
- `src/types_demo.py`: Examples of Python's built-in data types.
- `src/tuple_demo.py`: Specific examples for tuples (immutability, unpacking).
- `src/functions_demo.py`: Showcases function definitions and arguments.
- `src/conditionals_demo.py`: Demonstrates control flow with if-else and match.
- `src/indentation_demo.py`: Explains Python's block structure.
- `src/loops_demo.py`: Iteration examples.
- `src/classes_demo.py`: Basic Object-Oriented Programming.
