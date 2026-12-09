# Shortest Path Blitz

[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/arsalive-dot/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/arsalive-dot/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=makefun)

A fast Python 3.13 solver for single-source shortest-path queries on large
sparse directed graphs with non-negative integer edge weights, built for the
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on [make.fun](https://make.fun).

## How it runs

The program is `main.py` (standard library only). For each test case it reads
the case from `/input/<id>.in` and writes its answers to `/output/<id>.out`
(standard input and output are not used).

Input format: one line with `N M Q`, then `M` lines `u v w` (a directed edge
from `u` to `v` of weight `w`), then `Q` lines `s t` (one query each). Output:
one line per query, in input order, with the exact minimum total weight from
`s` to `t`, or `-1` when `t` is unreachable. `s == t` answers `0`.

## How it is fast

- One Dijkstra (binary heap, exact integers — no floats, so answers past
  2^53 stay exact) per distinct query source, never one per query.
- Each Dijkstra stops as soon as every target asked from that source is
  settled.
- Queries are grouped by source and deduplicated by `(s, t)` pair, so
  repeated pairs cost nothing extra.
- The graph is stored in CSR form (flat offset / neighbour / weight arrays)
  for tight inner loops, and the whole input is parsed in one pass with
  `map(int, ...)`.
- Handles the edge cases: unreachable targets (`-1`), `s == t` (`0`),
  parallel edges, self-loops and zero-weight edges and cycles.

## Local check

The four public examples in the kit all match their reference outputs
exactly, including the 13,003-node / 27,207-edge / 10,000-query practice
case (~0.12 s wall on this machine, cap 1.6 s). Randomized graphs were
cross-checked against an independent naive per-query Dijkstra.

## License

MIT — see [LICENSE](LICENSE).
