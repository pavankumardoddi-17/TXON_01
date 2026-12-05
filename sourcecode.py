
##TXON Python Development Internship - Task 01

# ----------------------------------------------------------------------
# Arithmetic functions
# ----------------------------------------------------------------------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot take modulus with zero.")
    return a % b


# ----------------------------------------------------------------------
# Unit conversion functions
# ----------------------------------------------------------------------
def convert_temperature(value, from_unit, to_unit):
    """Convert between Celsius (C), Fahrenheit (F) and Kelvin (K)."""
    # Normalise to Celsius first
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "K":
        celsius = value - 273.15
    else:
        raise ValueError(f"Unknown temperature unit: {from_unit}")

    if celsius < -273.15:
        raise ValueError("Temperature is below absolute zero.")

    if to_unit == "C":
        return celsius
    if to_unit == "F":
        return celsius * 9 / 5 + 32
    if to_unit == "K":
        return celsius + 273.15
    raise ValueError(f"Unknown temperature unit: {to_unit}")


# Factors expressed relative to a base unit (metre / kilogram)
DISTANCE_TO_METRE = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}

WEIGHT_TO_KG = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1.0,
    "t": 1000.0,
    "oz": 0.028349523125,
    "lb": 0.45359237,
}


def convert_with_factors(value, from_unit, to_unit, table, label):
    """Generic converter for linear unit tables (distance, weight)."""
    if from_unit not in table or to_unit not in table:
        raise ValueError(f"Unknown {label} unit. Choose from: {', '.join(table)}")
    return value * table[from_unit] / table[to_unit]


def convert_distance(value, from_unit, to_unit):
    return convert_with_factors(value, from_unit, to_unit, DISTANCE_TO_METRE, "distance")


def convert_weight(value, from_unit, to_unit):
    return convert_with_factors(value, from_unit, to_unit, WEIGHT_TO_KG, "weight")


# ----------------------------------------------------------------------
# Input helpers
# ----------------------------------------------------------------------
def read_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("  [!] Invalid number. Please try again.")


def read_unit(prompt, valid_units):
    """Keep asking until the user enters one of the valid units."""
    options = {u.lower(): u for u in valid_units}
    while True:
        raw = input(prompt).strip().lower()
        if raw in options:
            return options[raw]
        print(f"  [!] Invalid unit. Options: {', '.join(valid_units)}")


def fmt(number):
    """Format numbers neatly (no trailing .0, limited decimals)."""
    return f"{number:,.6f}".rstrip("0").rstrip(".")


# ----------------------------------------------------------------------
# Menu actions
# ----------------------------------------------------------------------
ARITHMETIC_OPS = {
    "1": ("Addition", "+", add),
    "2": ("Subtraction", "-", subtract),
    "3": ("Multiplication", "*", multiply),
    "4": ("Division", "/", divide),
    "5": ("Power", "^", power),
    "6": ("Modulus", "%", modulus),
}


def run_calculator():
    print("\n--- Calculator ---")
    for key, (name, symbol, _) in ARITHMETIC_OPS.items():
        print(f"  {key}. {name} ({symbol})")
    choice = input("Choose operation (1-6): ").strip()

    if choice not in ARITHMETIC_OPS:
        print("  [!] Invalid operation choice.")
        return

    name, symbol, func = ARITHMETIC_OPS[choice]
    a = read_number("Enter first number : ")
    b = read_number("Enter second number: ")

    try:
        result = func(a, b)
        print(f"\n  Result: {fmt(a)} {symbol} {fmt(b)} = {fmt(result)}")
    except ZeroDivisionError as err:
        print(f"\n  [!] Error: {err}")
    except OverflowError:
        print("\n  [!] Error: Result is too large to compute.")


def run_converter(title, units, func):
    print(f"\n--- {title} Conversion ---")
    print(f"  Units: {', '.join(units)}")
    value = read_number("Enter value: ")
    from_unit = read_unit("Convert from: ", units)
    to_unit = read_unit("Convert to  : ", units)

    try:
        result = func(value, from_unit, to_unit)
        print(f"\n  Result: {fmt(value)} {from_unit} = {fmt(result)} {to_unit}")
    except ValueError as err:
        print(f"\n  [!] Error: {err}")


def print_menu():
    print("\n" + "=" * 44)
    print("   TXON Calculator & Unit Converter")
    print("=" * 44)
    print("  1. Calculator")
    print("  2. Temperature Converter")
    print("  3. Distance Converter")
    print("  4. Weight Converter")
    print("  5. Exit")
    print("=" * 44)


def main():
    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_converter("Temperature", ["C", "F", "K"], convert_temperature)
        elif choice == "3":
            run_converter("Distance", list(DISTANCE_TO_METRE), convert_distance)
        elif choice == "4":
            run_converter("Weight", list(WEIGHT_TO_KG), convert_weight)
        elif choice == "5":
            print("\nThank you for using the calculator. Goodbye!")
            break
        else:
            print("  [!] Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Goodbye!")
