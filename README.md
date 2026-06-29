# harsha

A modular Python calculator with comprehensive test coverage.

## Modules

- **calculator.basic** - Addition, subtraction, multiplication, division
- **calculator.advanced** - Power, square root, factorial, logarithm
- **calculator.statistics** - Mean, median, mode, standard deviation
- **calculator.converter** - Temperature and distance unit conversions
- **calculator.engine** - Calculator class with chaining and history

## Usage

```python
from calculator import add, subtract, multiply, divide
from calculator import Calculator

# Direct function calls
result = add(2, 3)       # 5
result = divide(10, 3)   # 3.333...

# Calculator with chaining
calc = Calculator()
calc.set(10).add(5).multiply(2).subtract(10)
print(calc.result)    # 20.0
print(calc.history)   # ['set 10', '+ 5', '* 2', '- 10']
```

## Running Tests

```bash
pip install pytest pytest-cov
python -m pytest tests/ -v --cov=calculator --cov-report=term-missing
```
