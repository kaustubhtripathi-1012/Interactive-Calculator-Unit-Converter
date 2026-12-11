# Interactive Calculator & Unit Converter

A beginner-friendly, menu-driven Python CLI program for basic arithmetic and unit conversions.

## Project Requirements

- Basic arithmetic (`+`, `-`, `*`, `/`)
- Unit conversion (`km` to `miles`, `Celsius` to `Fahrenheit`, `kg` to `pounds`)
- Input validation with `while` loops

## Expected Outcome

Master fundamental Python syntax, conditionals, functions, and user inputs.

## Features

- **Basic Arithmetic**: Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`) with zero-division handling.
- **Unit Conversions** (factors stored in `CONVERSION_FACTORS`):
  - Kilometers to Miles (`1 km = 0.621371 miles`)
  - Celsius to Fahrenheit (`C * 9 / 5 + 32`)
  - Kilograms to Pounds (`1 kg = 2.20462 pounds`)
- **Input Validation**: Uses `while` loops and `try/except ValueError` so invalid text or empty inputs never crash the program.

## How to Run

```bash
python calculator.py
```
