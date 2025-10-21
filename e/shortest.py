from random import random

c = t = 0
while True:
    s = n = 0
    while s <= 1: s += random(); n += 1
    c += n; t += 1
    if t % 100000000 == 0: print(f"e ≈ {c/t} after {t:,} trials")
