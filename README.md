# 0/1 Knapsack Blitz — exact solver

Exact 0/1 knapsack solver in Python 3.13, standard library only, built for
the make.fun bounty `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`.

- `main.py` at the repository root reads a batch from `/input/<id>.in`
  and writes answers to `/output/<id>.out` (falls back to stdin/stdout
  for local testing).
- Per case it picks the cheapest exact method among:
  DP over capacity, DP over value, and meet-in-the-middle (n <= 34),
  or returns the total value directly when every usable item fits.
- No network, no third-party packages.
