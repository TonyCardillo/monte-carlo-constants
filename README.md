# monte-carlo-constants

A collection of mathematical constants generated using Monte Carlo algorithms.

## Philosophy

This project collects Monte Carlo methods that calculate mathematical constants using only **randomness** - no prior knowledge of the constant itself. Each algorithm demonstrates how pure chance and statistics can reveal fundamental mathematical truths.

## Structure

Each constant has its own directory containing two types of implementations:

- **`fastest.py`**: Most convergent algorithm (best accuracy per iteration)
- **`shortest.py`**: Most concise code (minimal implementation)

## Available Constants

### π (Pi ≈ 3.14159)
**Method**: Circle inscribed in a square
- Generate random points in a unit square
- Count how many fall inside the quarter circle
- Ratio of inside/total × 4 → π

```bash
python pi/fastest.py   # Full implementation with progress tracking
python pi/shortest.py  # Minimal 5-line version
```

### e (Euler's number ≈ 2.71828)
**Method**: Sum of random uniforms until exceeding 1
- Generate random numbers from [0,1) and sum them
- Count how many it takes for the sum to exceed 1
- Average count over many trials → e

**Theorem**: If you sum uniform [0,1) random variables until the sum exceeds 1, the expected number of variables equals e.

```bash
python e/fastest.py   # Full implementation with progress tracking
python e/shortest.py  # Minimal 5-line version
```

## Running the Algorithms

All implementations run indefinitely, printing periodic updates:

```bash
# Run any algorithm
python <constant>/fastest.py
# or
python <constant>/shortest.py
```

Press Ctrl+C to stop.

## Contributing

To add a new constant:
1. Create a directory for the constant
2. Implement `fastest.py` - optimized for convergence
3. Implement `shortest.py` - optimized for brevity
4. Ensure the method uses **only randomness** (no circular dependencies on the constant itself)
5. Document the mathematical principle behind the method

## Future Constants

Potential additions:
- √2 (square root of 2)
- φ (golden ratio)
- ln(2) (natural log of 2)
- Catalan's constant
- Apéry's constant ζ(3)
