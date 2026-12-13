"""Exact MST total, tuned for the make.fun blitz caps.

One C-level parse (bytes.split + map(int)), edges packed into single
integers (weight in the high bits, endpoints below) so the sort is a
plain integer sort with no tuple comparisons, then Kruskal with
path-halving union-find and an early stop the moment the tree closes.
Disconnected graphs answer -1; loops never join the tree.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return "-1\n"
    n = nums[0]
    if n <= 1:
        return "0\n"
    # Pack (w, u, v) into one int: w < 2**62, u and v < 2**16.
    edges = [
        (w << 32) | (u << 16) | v
        for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])
        if u != v
    ]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    par = parent
    siz = size
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # find with path halving, inlined for both ends
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue
        if siz[ru] < siz[rv]:
            ru, rv = rv, ru
        par[rv] = ru
        siz[ru] += siz[rv]
        total += e >> 32
        need -= 1
        if need == 0:
            return str(total) + "\n"
    return "-1\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
