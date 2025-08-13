# Aluminum Cutting Optimizer

This project is an aluminum cutting optimizer that helps to minimize waste by intelligently planning the cuts on both new and leftover rods.

## Description

The optimizer takes a list of required cut lengths, a list of available new rod lengths, and a list of leftover rod lengths. It then calculates a cutting plan that fulfills the requirements while minimizing the waste from new rods.

This is a classic cutting stock problem, and this solution uses a greedy heuristic called First Fit Decreasing to find a good cutting plan.

## How to Run

To run the optimizer, simply execute the `main.py` script:

```bash
python main.py
```

The script will print the cutting plan and a summary of the total waste.

## Algorithm

The optimization logic is based on the **First Fit Decreasing** algorithm:

1.  All the required cuts are sorted in descending order of their length.
2.  The algorithm first tries to place each cut on an available leftover rod.
3.  If a cut cannot be placed on any leftover rod, it tries to place it on a new rod that has already been used.
4.  If it still cannot be placed, a new rod is "purchased". The optimizer chooses the smallest available new rod that can fit the current cut.
5.  This process continues until all cuts are planned.

This approach is a heuristic, meaning it provides a good solution quickly, but it may not be the absolute optimal solution in all cases.
