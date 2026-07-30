# PY Calculator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.6+](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/downloads/)
[![CI](https://github.com/webkolog/py-calculator/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-calculator/actions)

**Version:** 1.0

**Created Date:** 2026-07-30

**Last Updated:** 2026-07-30

**Compatibility:** Python 3.6+

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

---

**PY Calculator** is a professional, terminal-based CLI application built with Python. Designed with a clean object-oriented architecture, it features robust error handling for mathematical constraints and an operations log that tracks your current calculation session.

## Features

- **Basic Arithmetic:** Addition, Subtraction, Multiplication, and Division.
- **Advanced Operations:** Exponents ($x^y$), Square Roots ($\sqrt{x}$), and Logarithms with customizable bases (defaulting to Base-10).
- **Session History:** Tracks all successful calculations performed during the runtime execution.
- **Robust Exception Handling:** Prevents crashes from zero-division errors, negative square roots, undefined logarithmic bounds, and invalid alphanumeric text entries.

## Installation

To run this application locally, ensure you have Python installed, then clone the repository and run the script:

```bash
# Clone the repository
git clone https://github.com/webkolog/py-calculator.git

# Navigate into the project directory
cd py-calculator

# Execute the application
python py-calculator.py

```

## Usage

### Using the Interactive Menu

Run the program to open the persistent console loop interface:

```text
=== PROFESSIONAL CALCULATOR ===
1. Addition (+)      5. Power (x^y)
2. Subtraction (-)   6. Square Root (√x)
3. Multiplication (*)7. Logarithm (log)
4. Division (/)      8. Operation History
0. Exit
Please select the operation you want to perform: 

```

### Scripting with the Class

You can also import and initialize the core calculator engine within other custom Python modules:

```python
from py_calculator import ProfessionalCalculator

# Initialize the Class Engine
calc = ProfessionalCalculator()

# Basic Calculation
sum_result = calc.add(10.5, 4.5) # Returns 15.0

# Advanced Operations
log_result = calc.logarithm(64, 4) # Returns 3.0 (log_4 of 64)

# Print Out the Tracking Logs
calc.show_history()

```

## Error Handling

The methods within the `ProfessionalCalculator` engine raise distinct native standard exceptions whenever mathematical boundary conditions are crossed, which are handled upstream:

* `ZeroDivisionError`: Raised if the divisor parameter is set to `0`.
* `ValueError`: Raised when attempting to take the square root of a negative value, or when passing inputs violating log constraints (e.g., number $\le 0$, base $\le 0$, or base $= 1$).

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for structural improvements, please feel free to open an issue or submit a pull request on the GitHub repository.

## Support

For any questions or support regarding the PY Calculator project, you can refer to the project's GitHub repository issues section or contact the author directly via the official portfolio site.
