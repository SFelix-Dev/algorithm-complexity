# Algorithm Complexity & Runtime Analysis

A two-part Python project that visualizes algorithmic complexity classes and empirically validates the Big-O runtime of a sorting algorithm.

## Part 1 — Growth Function Visualization (`growth_functions.py`)

Plots and compares eight asymptotic growth classes side by side using Matplotlib:

| Function | Notation |
|----------|----------|
| Constant | O(1) |
| Logarithmic | O(log n) |
| Linear | O(n) |
| Linearithmic | O(n log n) |
| Quadratic | O(n²) |
| Cubic | O(n³) |
| Exponential | O(2ⁿ) |
| Factorial | O(n!) |

Produces both an overlaid plot (log scale) and individual plots for each function.

## Part 2 — Sort Runtime Benchmarking (`sort_runtime_analysis.py`)

- Implements a custom O(n²) sort using two nested loops
- Benchmarks runtime across input sizes from N = 100 to N = 10,000
- Plots measured elapsed time as a scatter plot
- Overlays the theoretical quadratic curve to validate Big-O behavior

## How to Run

```bash
# Part 1
python growth_functions.py

# Part 2
python sort_runtime_analysis.py
```

## Technologies

- Python
- Matplotlib
- Python `time` module
- Python `math` module
