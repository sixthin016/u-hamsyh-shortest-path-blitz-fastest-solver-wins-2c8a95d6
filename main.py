"""Shortest Path Blitz: fastest single-source shortest-path solver.

Reads one case and writes one answer per query: the exact minimum total
weight of a directed path from s to t, or -1 when t is unreachable.

Grading: the case is the only *.in file in /input; answers go to
/output/<id>.out. Locally, MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR may
point elsewhere; with no input directory the case is read from stdin and
answers are written to stdout.
"""

import os
import sys
from heapq import heappush, heappop


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = ()
    for name in names:
        if name.endswith(".in"):
            case = name[:-3]
            in_path = in_dir + "/" + name
            out_path = out_dir + "/" + case + ".out"
            break
    if in_path is None:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, "rb") as f:
            data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source, then by target. Repeated (s, t) pairs land
    # in one list, so each distinct pair is searched once.
    by_src = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [i]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [i]
            else:
                lst.append(i)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    tgt_seen = [0] * n
    tgt_pos = [None] * n
    mark = 0
    for s, targets in by_src.items():
        mark += 1
        selfs = targets.pop(s, None)
        if selfs is not None:
            for i in selfs:
                ans[i] = 0
        need = len(targets)
        if need == 0:
            continue
        for t, plist in targets.items():
            tgt_seen[t] = mark
            tgt_pos[t] = plist
        heap = [(0, s)]
        seen[s] = mark
        dist[s] = 0
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if tgt_seen[u] == mark:
                for i in tgt_pos[u]:
                    ans[i] = d
                need -= 1
                if need == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd, v))

    text = "\n".join(map(str, ans))
    if out_path is None:
        sys.stdout.write(text)
        sys.stdout.write("\n")
    else:
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        with open(out_path, "w") as f:
            f.write(text)
            f.write("\n")


main()
