# 0/1 Knapsack Blitz — exact solver dispatching by the case bounds

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rqzaxbot2-oss/makefun-knapsack-run/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rqzaxbot2-oss/makefun-knapsack-run/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack for the make.fun 0/1 Knapsack Blitz: read a batch of cases from `/input/<id>.in`,
write one line per case to `/output/<id>.out` — the maximum total value within capacity, as an exact
integer. Standard library only, deterministic, no network.

Method: unusable items (over capacity, or zero value) are dropped; if everything usable fits, the
answer is the total value. Otherwise the cheaper of DP-by-weight and DP-by-value runs when its cell
count is small, and meet-in-the-middle (enumerate both halves, prune dominated subsets, binary-search
the complement) handles the small-n cases with huge weights and values. Slice/map DP variants and a
CSR adjacency solver measured slower in CPython and were left out. On the public practice pack
(20 cases, ~1.3M DP cells) it matches the reference answers exactly in about 44 ms locally.

Run locally:

```sh
python main.py input.in output.out
```