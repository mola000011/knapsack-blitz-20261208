# Knapsack Blitz — Adaptive Exact Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mola000011/knapsack-blitz-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/mola000011/knapsack-blitz-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack batch solver, Python 3 standard library only.
Reads `/input/<id>.in`, writes one optimal value per case to
`/output/<id>.out`.

Per case an adaptive dispatcher picks the cheapest exact method:
all-items-fit sum, Pareto-frontier merge of nondominated
(weight, value) pairs under a work budget, capacity DP, value DP,
or meet-in-the-middle. If the frontier blows up past its budget the
solver falls back to the cheapest bounded method, so every case is
answered exactly and fast.
