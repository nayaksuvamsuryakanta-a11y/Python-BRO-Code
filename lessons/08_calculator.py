# Chapter 08: Calculator
# Course timestamp: 01:00:06
# Watch: https://youtu.be/ix9cRaBkVe0?t=3606

print("Chapter 08: Calculator")


def calculate(num1: float, operator: str, num2: float) -> float | None:
    """Return the result of applying operator to num1 and num2, or None if invalid."""
    match operator:
        case "+":
            return num1 + num2
        case "-":
            return num1 - num2
        case "*":
            return num1 * num2
        case "/":
            if num2 == 0:
                print("Error: division by zero")
                return None
            return num1 / num2
        case _:
            print(f"Error: invalid operator '{operator}'")
            return None


def _to_number(text: str) -> float | None:
    try:
        return float(text)
    except ValueError:
        print(f"Error: '{text}' is not a number")
        return None


def main() -> None:
    while True:
        num1 = _to_number(input("Enter the first number: "))
        if num1 is None:
            continue

        operator = input("Enter an operator (+, -, *, /): ").strip()

        num2 = _to_number(input("Enter the second number: "))
        if num2 is None:
            continue

        result = calculate(num1, operator, num2)
        if result is not None:
            print(f"{num1} {operator} {num2} = {result}")

        again = input("Do you want to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()