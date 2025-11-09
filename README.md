# monte-carlo-constants
A collection of mathematical constants generated using Monte Carlo algorithms

## Constants Implemented

### π (Pi) - `monte_carlo_pi.py`
Uses the classic circle-in-square method: randomly generates points in a unit square and calculates the ratio of points falling inside a quarter-circle to estimate π.

### e (Euler's Number) - `monte_carlo_e.py`
Uses the uniform sums method: repeatedly adds random [0,1) values until their sum exceeds 1. The expected count of values needed is exactly e.

## Philosophy

Each implementation extracts mathematical constants from pure randomness, without using the constants themselves in the calculation. The power of probability theory allows us to discover these fundamental values through statistical sampling alone.
