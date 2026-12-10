"""Fast exact shortest-path solver (make.fun "Shortest Path Blitz").

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
Input: N M Q, then M directed edges "u v w", then Q queries "s t".
Output: one line per query, the least total path weight (exact Python int,
never a float -- totals can pass 2**53), or -1 if unreachable; s == t is 0.

Algorithm: group queries by distinct source and run Dijkstra (heapq) once
per source, stopping early as soon as every target asked from that source
is settled. Queries are deduplicated per (source, target) pair, so repeated
queries cost nothing extra. Adjacency is a list of (neighbour, weight)
tuples; the hot loop binds heapq push/pop and the distance list locally.
"""

import os
import sys
from heapq import heappop, heappush

INF = 10 ** 18


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; within a source, dedupe targets.
    # queries_by_src: src -> {target: [query indices]}
    queries_by_src = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        d = queries_by_src.get(s)
        if d is None:
            queries_by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    for s, targets in queries_by_src.items():
        # Fast path: the only target asked from this source is the source
        # itself (common in the no-edges test) -- answer 0, no search.
        if len(targets) == 1 and s in targets:
            for qi in targets[s]:
                ans[qi] = 0
            continue
        # Fresh distances for this source (only touched nodes are reset,
        # via the visited list, so repeated sources stay cheap).
        visited = []
        dist[s] = 0
        visited.append(s)
        heap = [(0, s)]
        push = heappush
        pop = heappop
        remaining = len(targets)
        while heap and remaining:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if u in targets:
                for qi in targets[u]:
                    ans[qi] = du
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        visited.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in visited:
            dist[v] = INF
    return "\n".join(map(str, ans)) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    try:
        names = sorted(os.listdir(in_dir))
        for name in names:
            if name.endswith(".in"):
                in_path = os.path.join(in_dir, name)
                break
    except OSError:
        in_path = None
    if in_path is None:
        # Fallback: pipe mode (stdin -> stdout), for local testing.
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.basename(in_path)
    stem = base[:-3] if base.endswith(".in") else base
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
