"""Exact minimum spanning tree, built for CPU time.

Speed plan, in order of impact:
1. Parse with bytes.split + map(int, ...) -- both run in C.
2. Pack every edge into ONE Python int: (weight << 2b) | (u << b) | v,
   where b is the bit width of the vertex count. Sorting plain ints in
   C beats sorting tuples or key-lambda records by a wide margin, and
   the packed form decodes with two shifts and a mask in the DSU loop.
   Weights may be huge (the practice case reaches ~4.6e18) or negative;
   packing preserves order for any integer weight because the vertex
   fields occupy only the low 2b bits.
3. Kruskal with union-by-size and path halving, stopping the moment
   the tree has n-1 edges -- dense graphs never scan the heavy tail.
4. Disconnected graphs print -1; a single vertex prints 0.
Input is the only file in /input, answer goes to /output/<id>.out.
Standard library only, deterministic, no recursion.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n, m = nums[0], nums[1]
    if n <= 1:
        return 0
    body = nums[2:2 + 3 * m]
    b = n.bit_length()
    mask = (1 << b) - 1
    shift = b + b
    edges = [(w << shift) | (u << b) | v
             for u, v, w in zip(body[0::3], body[1::3], body[2::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    P, S = parent, size
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> b) & mask
        v = e & mask
        # find with path halving, inlined for both endpoints
        ru = u
        while P[ru] != ru:
            P[ru] = P[P[ru]]
            ru = P[ru]
        rv = v
        while P[rv] != rv:
            P[rv] = P[P[rv]]
            rv = P[rv]
        if ru == rv:
            continue
        if S[ru] < S[rv]:
            ru, rv = rv, ru
        P[rv] = ru
        S[ru] += S[rv]
        total += e >> shift
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
