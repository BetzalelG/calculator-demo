# Python Calculator

A small command-line calculator that adds, subtracts, multiplies, and divides. Its functions can also be imported into other Python code.

It needs Python 3 and has no third-party dependencies.

## Usage

From the project folder, run:

```bash
python calculator.py
```

Type one calculation at a time as `<number> <operator> <number>`:

```text
Basic Calculator — enter '<num1> <op> <num2>' (e.g., 12 * 4) or 'q' to quit.
> 12 * 4
= 48.0
> 7 / 2
= 3.5
> 5 / 0
Math error: Cannot divide by zero.
> q
Goodbye.
```

- **Operators:** `+`, `-`, `*`, `/`
- **Spaces are required:** `2 + 3` works, `2+3` does not.
- **One operation per line:** longer expressions such as `1 + 2 + 3` and parentheses are not supported.
- **Numbers:** integers, decimals, and negatives are accepted; `nan` and `inf` are rejected. Results are shown as decimals.
- **To quit:** enter `q`, `quit`, or `exit`.

## Use as a module

```python
from calculator import add, evaluate_expression

add(2, 3)                        # 5
evaluate_expression(10, "/", 4)  # 2.5
```

| Function | Description |
| --- | --- |
| `add(a, b)` | Returns `a + b` |
| `subtract(a, b)` | Returns `a - b` |
| `multiply(a, b)` | Returns `a * b` |
| `divide(a, b)` | Returns `a / b`; raises `ZeroDivisionError` if `b` is zero |
| `evaluate_expression(a, op, b)` | Applies the operator `op`; raises `ValueError` if it is unsupported |
| `parse_number(raw)` | Converts text to a finite `float`; raises `ValueError` if it can't |
| `run_cli()` | Starts the interactive calculator |

## Development

Run the tests:

```bash
python -m unittest
```

Optionally, install the [pre-commit](https://pre-commit.com) hooks, which lint and format the code and scan for secrets on each commit:

```bash
pip install pre-commit
pre-commit install
```

To add an operator, write its function in `calculator.py` and register it in the `OPERATIONS` dictionary. Also update the operator lists in the error messages, and add a test in `test_calculator.py`.
