"""Basic arithmetic calculator supporting addition, subtraction, multiplication, and division."""

from typing import Callable, Dict, Union

Number = Union[int, float]
Operation = Callable[[Number, Number], Union[Number, float]]


def add(a: Number, b: Number) -> Number:
    """Return the sum of a and b."""
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference (a - b)."""
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of a and b."""
    return a * b


def divide(a: Number, b: Number) -> float:
    """Return the quotient (a / b). Raises ZeroDivisionError if b is zero."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


OPERATIONS: Dict[str, Operation] = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def parse_number(raw: str) -> float:
    """Convert raw user input to a finite float."""
    value = float(raw.strip())
    if value != value or value in (float("inf"), float("-inf")):
        raise ValueError("Number must be finite.")
    return value


def evaluate_expression(a: Number, op: str, b: Number) -> Union[Number, float]:
    """Evaluate a binary operation (+, -, *, /)."""
    func = OPERATIONS.get(op)
    if func is None:
        raise ValueError(f"Unsupported operator '{op}'. Use +, -, *, or /.")
    return func(a, b)


def run_cli(input_func=input, output_func=print) -> None:
    """Run an interactive CLI loop until the user quits or closes input."""
    output_func(
        "Basic Calculator — enter '<num1> <op> <num2>' (e.g., 12 * 4) or 'q' to quit."
    )

    while True:
        try:
            line = input_func("> ")
        except EOFError:
            output_func("\nExiting calculator.")
            break

        cleaned = line.strip()
        if not cleaned:
            continue
        if cleaned.lower() in {"q", "quit", "exit"}:
            output_func("Goodbye.")
            break

        parts = cleaned.split()
        if len(parts) != 3:
            output_func("Format error: expected '<number> <+|-|*|/> <number>'.")
            continue

        raw_a, op, raw_b = parts
        try:
            a = parse_number(raw_a)
            b = parse_number(raw_b)
            result = evaluate_expression(a, op, b)
        except ValueError as exc:
            output_func(f"Input error: {exc}")
        except ZeroDivisionError as exc:
            output_func(f"Math error: {exc}")
        else:
            output_func(f"= {result}")


if __name__ == "__main__":
    run_cli()
