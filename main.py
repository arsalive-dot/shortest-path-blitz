"""Shortest Path Blitz — single-source shortest-path queries.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out
(stdin/stdout are not used). Python 3.13, standard library only.

Method: one Dijkstra (binary heap, exact integers) per distinct query
source, stopping as soon as every target asked from that source is
settled. Queries are grouped by source and deduplicated by pair, so a
repeated (s, t) costs nothing extra. The graph is stored in CSR form
(flat offset / neighbour / weight arrays) for tight inner loops.
"""

import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def locate_paths():
    """Return (input_path, output_path) for this run."""
    in_dir = "/input"
    if os.path.isdir(in_dir):
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                stem = name[:-3]
                return os.path.join(in_dir, name), "/output/" + stem + ".out"
    if len(sys.argv) > 2:
        return sys.argv[1], sys.argv[2]
    if len(sys.argv) > 1:
        return sys.argv[1], sys.argv[1] + ".out"
    return None, None


def main():
    in_path, out_path = locate_paths()
    if in_path is None:
        return

    with open(in_path, "rb") as f:
        a = list(map(int, f.read().split()))

    n = a[0]
    m = a[1]
    q = a[2]

    # ---- build CSR adjacency: off[u]..off[u+1] indexes to[] / wt[] ----
    deg = [0] * n
    for i in range(3, 3 + 3 * m, 3):
        deg[a[i]] += 1

    off = [0] * (n + 1)
    s = 0
    for i in range(n):
        s += deg[i]
        off[i + 1] = s

    to = [0] * m
    wt = [0] * m
    cur = off[:-1]
    for i in range(3, 3 + 3 * m, 3):
        u = a[i]
        p = cur[u]
        cur[u] = p + 1
        to[p] = a[i + 1]
        wt[p] = a[i + 2]
    del deg, cur

    # ---- read queries, group by source, deduplicate pairs ----
    # src_queries: source -> {target: [query indices]}
    base = 3 + 3 * m
    src_queries = {}
    for qi in range(q):
        s = a[base + 2 * qi]
        t = a[base + 2 * qi + 1]
        d = src_queries.get(s)
        if d is None:
            src_queries[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)
    del a

    ans = [0] * q

    heappush_local = heappush
    heappop_local = heappop

    for s, targets in src_queries.items():
        # Targets asked from this source; s == t answers 0 at once.
        remaining = 0
        need = bytearray(n)
        for t in targets:
            if t == s:
                for qi in targets[t]:
                    ans[qi] = 0
            else:
                need[t] = 1
                remaining += 1
        if remaining == 0:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            du, u = heappop_local(heap)
            if du != dist[u]:
                continue
            if need[u]:
                need[u] = 0
                remaining -= 1
                if remaining == 0:
                    # Every target settled; dist[] now holds all answers.
                    break
            base = off[u]
            end = off[u + 1]
            for j in range(base, end):
                v = to[j]
                nd = du + wt[j]
                if nd < dist[v]:
                    dist[v] = nd
                    heappush_local(heap, (nd, v))

        for t, qidxs in targets.items():
            if t == s:
                continue
            d = dist[t]
            a = -1 if d == INF else d
            for qi in qidxs:
                ans[qi] = a

    out = "\n".join(map(str, ans))
    if out:
        out += "\n"
    with open(out_path, "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
