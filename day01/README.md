# Day 1: Circular Dial Simulation

## Problem Summary

Simulate a circular dial numbered 0-99 that responds to rotation instructions:
- Dial starts at position 50
- Instructions format: `L68` (left 68 clicks) or `R48` (right 48 clicks)
- Dial wraps around: 0-1 = 99, 99+1 = 0
- Count how many times the dial lands on position 0

## Why Python?

**Advantages:**
- Fast setup - no compilation, minimal boilerplate
- Modulo operator `%` handles wrapping elegantly
- Clean parsing with string slicing
- pytest provides quick test feedback
- Good baseline for comparing other languages later

**Key insights:**
- This is pure modular arithmetic: `(position ± distance) % 100`
- The problem is sequential - process each instruction in order
- Edge cases matter: wrapping at 0 and 99

## Solution Approach

1. **Parse:** Extract direction (L/R) and distance from each line
2. **Simulate:** Apply modular arithmetic for each rotation
3. **Track:** Count each time position lands on 0
4. **Test:** Verify with example (should hit 0 three times)

## Running

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install pytest

# Run solution
python solution.py

# Run tests
pytest test_solution.py -v
```

## Results

- Part 1: _[Paste answer here after solving]_
- Part 2: _[Paste answer here after solving]_
