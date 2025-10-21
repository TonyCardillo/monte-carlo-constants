from random import random
from math import sqrt

i = t = 0
while True:
    if sqrt(random()**2 + random()**2) <= 1: i += 1
    t += 1
    if t % 100000000 == 0: print(f"π ≈ {4*i/t} after {t:,} samples")
