# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rezaaanyadua/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rezaaanyadua/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on large sparse directed graphs: it reads one case from `/input/<id>.in` and writes one exact answer per query to `/output/<id>.out` — the minimum total weight from `s` to `t`, or `-1` when `t` is unreachable.

## Algorithm

Dijkstra with a binary heap (`heapq`), run once per distinct query source, stopping as soon as every target asked from that source is settled. Distances are exact Python integers — weights reach 10^12 and path totals pass 2^53, so no floats anywhere. Queries are grouped by source (repeated pairs are answered from one search), the input is parsed in one `bytes.split` + `map(int, ...)` pass, and per-source distances live in a dict, so a fresh source costs O(1) instead of an O(N) reset. Handles self-loops, parallel edges, zero-weight edges and cycles, and `s = t` (answer `0`).

## Run it

```sh
python3 main.py
```

The program reads the single case file in `/input` and writes its answers to `/output/<id>.out`. For a local run without `/input`:

```sh
mkdir -p /tmp/sp_in /tmp/sp_out
cp <case>.in /tmp/sp_in/
MAKEFUN_INPUT_DIR=/tmp/sp_in MAKEFUN_OUTPUT_DIR=/tmp/sp_out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rezaaanyadua&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
