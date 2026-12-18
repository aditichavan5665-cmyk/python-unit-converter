"""EdBytes practice pack: a unit converter built from functions.

Run:  python converter.py      (Windows: py -3 converter.py)
Uses only the Python standard library. All values are practice values.
"""

# Conversion facts you may use:
#   Fahrenheit = Celsius * 9 / 5 + 32
#   1 kilometre = 0.621371 miles
#   1 kilogram  = 2.20462 pounds


def celsius_to_fahrenheit(celsius):
    # TODO: return the temperature in Fahrenheit as a number. Do not print here.
    return None


def km_to_miles(km):
    # TODO: return the distance in miles as a number.
    return None


def kg_to_pounds(kg):
    # TODO: return the mass in pounds as a number.
    return None


MENU = {
    "1": ("Celsius to Fahrenheit", celsius_to_fahrenheit),
    "2": ("Kilometres to miles", km_to_miles),
    "3": ("Kilograms to pounds", kg_to_pounds),
}


def read_number(prompt):
    """Ask until the user types a number, then return it as a float."""
    text = input(prompt)
    # TODO: this crashes on blank input or text such as abc.
    # Keep asking, with a friendly message, until float(text) succeeds.
    return float(text)


def main():
    print("Unit converter practice. Type q to quit.")
    while True:
        for key, (label, _) in MENU.items():
            print(f"  {key}. {label}")
        choice = input("Choose 1-3 or q: ").strip().lower()
        if choice == "q":
            print("Goodbye.")
            break
        # TODO: if choice is not a key in MENU, print a helpful message and ask again.
        label, convert = MENU[choice]
        value = read_number("Enter the value to convert: ")
        result = convert(value)
        if result is None:
            print("This conversion is not finished yet. Complete the TODOs in converter.py.")
        else:
            # TODO: print the result rounded to two decimal places with a clear label.
            print(result)


if __name__ == "__main__":
    main()
