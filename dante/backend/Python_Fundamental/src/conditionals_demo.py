def run_conditionals_demo():
    print("\n--- Python Fundamental: Conditionals ---")

    score = 85
    print(f"Current Score: {score}")

    # 1. basic if-elif-else
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "D"
    print(f"Grade based on score: {grade}")

    # 2. Logical Operators
    is_weekend = True
    is_sunny = False

    if is_weekend and not is_sunny:
        print("Stay home and code!")
    elif is_weekend and is_sunny:
        print("Go to the park!")
    else:
        print("Time to work.")

    # 3. Match Case (Python 3.10+)
    day = "Monday"
    match day:
        case "Monday":
            day_type = "Weekday"
        case "Saturday" | "Sunday":
            day_type = "Weekend"
        case _:
            day_type = "Unknown"
    print(f"Day type ({day}): {day_type}")

if __name__ == "__main__":
    run_conditionals_demo()
