# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/andriseptiansss/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/andriseptiansss/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact shortest-path solver for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty ($2 in USDC).

## Algorithm

Grouped Dijkstra with early stop, in pure Python 3.13 standard library:

1. **Parse fast** — read the whole input file as bytes and `map(int, data.split())`.
2. **Group queries by distinct source** — Dijkstra runs once per source, never once per query. Within a source, identical `(source, target)` pairs are deduplicated.
3. **Dijkstra with a binary heap (`heapq`)** over exact Python integers — never floats, so path totals past 2^53 stay exact. Zero-weight edges and 0-cycles are handled naturally (a node is only settled when popped with its final distance).
4. **Early stop** — the search ends as soon as every target asked from that source is settled; the rest of the graph is never explored.
5. **Cheap resets** — distances are reset only for nodes actually touched (tracked in a `visited` list), not for all N nodes per source. A source whose only target is itself answers 0 with no search at all.

`s == t` answers 0; unreachable targets answer -1. Answers are written in input query order.

## Run it

Grading mode (reads the single case in `/input`, writes `/output/<id>.out`):

```sh
python3 main.py
```

Local test mode (custom dirs, or pipe mode when no `/input` file exists):

```sh
MAKEFUN_INPUT_DIR=./input MAKEFUN_OUTPUT_DIR=./output python3 main.py
printf '4 4 2\n0 1 5\n1 2 3\n0 2 20\n2 3 7\n0 3\n3 0\n' | python3 main.py
# 15
# -1
```

## Tests

Verified against all 4 public examples from the kit (exact match, including the practice test), 17 hand-written edge cases (self-loops, parallel edges, 0-edges/0-cycles, answers of 10^9+1 / 2^31 / 2×10^13, repeated queries), 300 random small graphs checked against a Floyd-Warshall brute force (300/300), and a generated near-bound case (25,000 nodes, 60,000 edges, 50,000 queries) in ~0.48 s wall time including interpreter start — well under the 1.65 s cap.

---

Entered on [make.fun](https://make.fun/?ref=5n4j6ga1&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards
