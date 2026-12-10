# minimum-spanning-tree-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/minimum-spanning-tree-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gading123-alt/minimum-spanning-tree-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree total for graphs up to 50,000 vertices and
100,000 edges with weights up to 2^62 − 1, built for least CPU time: every
hot step that can run in C does, and the Python-level Kruskal scan stops
the moment the tree is complete.

## Method

- **Parse in C:** `map(int, data.split())` tokenises and converts integers
  in C. Exact Python integers throughout — weights near 2^53–2^54 and
  totals past 2^63 stay exact; no float ever touches a weight.
- **Edges in C:** `zip(it, it, it)` over the single number iterator builds
  `(u, v, w)` tuples with no slicing copies; `sort(key=itemgetter(2))` is
  a C Timsort on the exact weights.
- **Kruskal scan:** iterative path halving (a 49,800-vertex chain cannot
  hit the recursion limit), union by size, and a same-parent shortcut that
  skips both find walks when the endpoints already share a parent — the
  common case in star and repeated-weight graphs. The scan breaks at
  n − 1 taken edges, so the dense shape (390 vertices, 77,865 edges) only
  walks the lightest few thousand edges.
- **Header fast paths:** one vertex answers 0 and fewer than n − 1 edges
  answers −1 before the edge list is parsed. Loops, repeated edges, zero
  weights and disconnected graphs (including an isolated vertex) all fall
  out of the same scan.

Alternatives benchmarked and rejected on synthetic graphs shaped like the
hidden suite (dense / star / chain / repeated weights / disconnected):
slice-zip `(w, u, v)` tuples, packed single-integer edges, byte-token
weights sorted by (length, bytes), and `eval`/`json` parsing — the shipped
pipeline was fastest or tied on every shape.

## Verification

- All 7 public examples from the dev kit reproduce the reference outputs
  exactly, including the practice test (17,600 vertices, 50,600 edges):
  `16852277187083699135348`.
- 300 random small graphs (loops, zero and 2^62-scale weights,
  disconnected) match an independent Prim implementation, 0 failures.
- Two runs on the practice test produce byte-identical output.

## Run it

```sh
python3 main.py   # reads the only file in /input, writes /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
