"""Minimum Spanning Tree Blitz — exact MST solver (Kruskal + union-find).

Reads the graph from /input/<id>.in (the only file in /input) and writes the
exact MST total weight, or -1 when the graph is disconnected, to
/output/<id>.out. Standard input is closed and standard output is not read,
so all I/O goes through those files.

Python 3.13, standard library only. No network, no third-party imports.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the exact MST total weight, or -1 when disconnected."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    # Edges as (weight, u, v) so a plain tuple sort orders by weight.
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue  # a loop can never join the tree; skip both finds
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    name = os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    stem = os.path.splitext(name)[0]
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "wb") as fh:
        fh.write(str(answer).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
