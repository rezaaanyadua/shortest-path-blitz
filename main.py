#!/usr/bin/env python3
"""shortest-path-blitz: single-source shortest path solver.

Reads one case from /input/<id>.in and writes one answer per query to
/output/<id>.out (see RULES.txt: standard input/output are not used).

Algorithm: Dijkstra with a binary heap (heapq), run once per distinct
query source, stopping as soon as every target asked from that source is
settled. Distances are exact Python ints (weights go to 10**12 and path
totals pass 2**53, so no floats anywhere).

Speed notes:
  * the whole input is parsed in one go with bytes.split + map(int, ...);
  * edges and queries are consumed with zip() over one iterator, which
    beats index arithmetic in the build loops;
  * per-source distances live in a dict, so a fresh source costs O(1)
    instead of an O(N) list reset, and the bound .get is reused;
  * repeated (source, target) pairs are answered from one search.
"""

import os
import sys
from heapq import heappop, heappush
from itertools import islice

INF = 1 << 62  # above any possible path: (N-1) * 10**12 < 2.5e16


def solve(data):
    nums = list(map(int, data.split()))
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for u, v, w in islice(zip(it, it, it), m):
        adj[u].append((v, w))

    # Group queries by source: one Dijkstra run answers them all.
    by_src = {}
    for qi, (s, t) in enumerate(islice(zip(it, it), q)):
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(qi, t)]
        else:
            lst.append((qi, t))

    ans = [-1] * q
    push = heappush
    pop = heappop

    for s, qlist in by_src.items():
        targets = set()
        for _, t in qlist:
            targets.add(t)

        dist = {s: 0}
        get = dist.get
        got = {}

        if s in targets:
            targets.discard(s)
            got[s] = 0
            if not targets:
                for qi, _ in qlist:
                    ans[qi] = 0
                continue

        heap = [(0, s)]
        remaining = len(targets)
        while heap:
            d, u = pop(heap)
            if d != get(u):
                continue
            if u in targets:
                got[u] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < get(v, INF):
                    dist[v] = nd
                    push(heap, (nd, v))

        for qi, t in qlist:
            d = got.get(t)
            if d is not None:
                ans[qi] = d

    return "\n".join(map(str, ans)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    except OSError:
        names = []
    if names:
        case_id = names[0][:-3]
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            data = f.read()
        out_path = os.path.join(out_dir, case_id + ".out")
        with open(out_path, "w") as f:
            f.write(solve(data))
    else:
        # No /input (local runs only): fall back to stdin/stdout.
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
