# 1. Base Class (Like Java 'class Vehicle')
class Vehicle:
    """Base class to demonstrate inheritance."""
    __brand: str

    def __init__(self, brand: str):
        self.__brand = brand

    @property
    def brand(self) -> str:
        """Getter for the private brand attribute."""
        return self.__brand

    def move(self):
        """Method to be overridden."""
        print(f"  The {self.__brand} is now moving...")

# 2. Subclass with Inheritance (Like Java 'class Car extends Vehicle')
class Car(Vehicle):
    """Subclass inheriting from Vehicle."""
    __model: str
    __year: int
    __mileage: int

    def __init__(self, brand: str, model: str, year: int):
        # Call the parent constructor (Like super(brand) in Java)
        super().__init__(brand)
        self.__model = model
        self.__year = year
        self.__mileage = 0

    # --- Overriding (Polymorphism) ---
    def move(self):
        """Specialized implementation for Car."""
        print(f"  The {self.brand} {self.__model} is driving on its 4 wheels!")

    def __str__(self):
        """toString() equivalent."""
        return f"[Car Object]: {self.__year} {self.brand} {self.__model}"

# --- DEMONSTRATION ---
def run_classes_demo():
    print("\n--- Python Fundamental: OOP ---")

    # Create an instance of the subclass
    my_car = Car("Toyota", "Camry", 2024)

    # 1. Demonstration of Inheritance
    # my_car uses the 'brand' property inherited from Vehicle
    print(f"Brand (Inherited from Vehicle): {my_car.brand}")

    # 2. Demonstration of Polymorphism (Method Overriding)
    # This calls Car's 'move' which overrides Vehicle's 'move'
    my_car.move()

    # 3. Demonstration of toString() (Python's __str__)
    print(f"Full Identity: {my_car}")

if __name__ == "__main__":
    run_classes_demo()
