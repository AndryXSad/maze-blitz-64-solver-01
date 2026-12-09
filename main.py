"""64-Maze Blitz: shortest 4-directional path per maze, file to file.

Reads the single batch file in /input/<id>.in and writes one answer line per
maze to /output/<id>.out. Standard input and output are not used.

Method: bidirectional breadth-first search over a flat grid padded with one
ring of walls. Both searches expand one whole layer per round, the smaller
frontier first inside a round; the first round that finds any meeting edge
yields the shortest path (the minimum candidate over that layer). A flat
padded grid means neighbours are plain index arithmetic (p-1, p+1, p-W, p+W)
and no bounds checks are needed: the wall ring stops every step. Walls are
pre-marked as visited with a single C-speed bytes.translate, so the inner
loop only tests one byte per neighbour and never touches a dict, a set, or
a coordinate pair. Distances live in one plain int list, written once per
cell when it is first claimed. One fast path up front: if E sits next to S
the answer is 1 with no search at all.
"""

import os

_IN_DIR = os.environ.get("MAZE_INPUT_DIR", "/input")
_OUT_DIR = os.environ.get("MAZE_OUTPUT_DIR", "/output")

_WALL = 35  # ord('#')
# bytes.translate table: '#' -> 3 (wall), every other byte -> 0 (open).
_TAB = bytes(3 if i == _WALL else 0 for i in range(256))


def _solve(g, W, s, e):
    """Shortest steps from s to e on padded flat grid g of width W, or -1."""
    seen = g.translate(_TAB)  # 3 = wall, 0 = open, 1 = reached from S, 2 = from E
    dist = [0] * len(g)
    seen[s] = 1
    seen[e] = 2
    # Fast path: E adjacent to S needs no search (seen[e] is the only 2).
    if seen[s - 1] == 2 or seen[s + 1] == 2 or seen[s - W] == 2 or seen[s + W] == 2:
        return 1
    fs = [s]
    fe = [e]
    ds = 0
    de = 0
    while fs and fe:
        if len(fs) <= len(fe):
            # Expand one layer from S.
            d = ds + 1
            nfs = []
            ap = nfs.append
            best = None
            for u in fs:
                v = u - 1
                sv = seen[v]
                if not sv:
                    seen[v] = 1
                    dist[v] = d
                    ap(v)
                elif sv == 2:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u + 1
                sv = seen[v]
                if not sv:
                    seen[v] = 1
                    dist[v] = d
                    ap(v)
                elif sv == 2:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u - W
                sv = seen[v]
                if not sv:
                    seen[v] = 1
                    dist[v] = d
                    ap(v)
                elif sv == 2:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u + W
                sv = seen[v]
                if not sv:
                    seen[v] = 1
                    dist[v] = d
                    ap(v)
                elif sv == 2:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
            if best is not None:
                return best
            fs = nfs
            ds = d
        else:
            # Expand one layer from E (roles of 1 and 2 swapped).
            d = de + 1
            nfe = []
            ap = nfe.append
            best = None
            for u in fe:
                v = u - 1
                sv = seen[v]
                if not sv:
                    seen[v] = 2
                    dist[v] = d
                    ap(v)
                elif sv == 1:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u + 1
                sv = seen[v]
                if not sv:
                    seen[v] = 2
                    dist[v] = d
                    ap(v)
                elif sv == 1:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u - W
                sv = seen[v]
                if not sv:
                    seen[v] = 2
                    dist[v] = d
                    ap(v)
                elif sv == 1:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
                v = u + W
                sv = seen[v]
                if not sv:
                    seen[v] = 2
                    dist[v] = d
                    ap(v)
                elif sv == 1:
                    c = d + dist[v]
                    if best is None or c < best:
                        best = c
            if best is not None:
                return best
            fe = nfe
            de = d
    return -1


def main():
    names = sorted(n for n in os.listdir(_IN_DIR) if n.endswith(".in"))
    if not names:
        names = sorted(os.listdir(_IN_DIR))
    name = names[0]
    with open(os.path.join(_IN_DIR, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    idx = 1
    out = []
    for _ in range(t):
        r, c = lines[idx].split()
        R = int(r)
        C = int(c)
        idx += 1
        W = C + 2
        g = bytearray(b"#" * ((R + 2) * W))
        for ri in range(R):
            row = lines[idx]
            idx += 1
            base = (ri + 1) * W + 1
            g[base:base + C] = row
        s = g.find(b"S")
        e = g.find(b"E")
        out.append(str(_solve(g, W, s, e)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(_OUT_DIR, exist_ok=True)
    with open(os.path.join(_OUT_DIR, stem + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


if __name__ == "__main__":
    main()
