# Noncrossing spanning trees

Number vertices in their circular order. Define `tree[l][r]` as the
number of noncrossing spanning trees on the inclusive interval `[l,r]`,
and `boundary[l][r]` as the number of those trees containing edge `(l,r)`.
A singleton has one tree.

If `(l,r)` is allowed, removing that edge separates a boundary-edge tree
into two trees on `[l,k]` and `[k+1,r]`, for one unique split `k`.
The components must be contiguous: interleaving connected components on
a circle would force a crossing. Thus

```
boundary[l][r] = allowed[l][r] * sum(tree[l][k] * tree[k+1][r])
                                             k = l .. r-1
```

For an arbitrary tree, let `(l,p)` be the first edge on its unique path
from `l` to `r`. The tree splits at vertex `p` into a boundary-edge tree
on `[l,p]` and a tree on `[p,r]`. An edge connecting vertices strictly
on opposite sides of `p` would cross `(l,p)`, or would connect the two
sides without `p` and contradict the chosen unique path. Consequently,

```
tree[l][r] = sum(boundary[l][p] * tree[p][r])
                    p = l+1 .. r
```

Both decompositions are unique and reversible, so neither omits nor
duplicates any valid tree. Process intervals in increasing length,
computing their boundary state before their unrestricted state.
All operations are modulo 1,000,000,007; signed 64-bit arithmetic safely
holds a product plus a reduced accumulator.

Time complexity is O(n^3), and space complexity is O(n^2).

Build with `cmake . && make`, then run `python3 tests/check.py`.
The tests compare small random graphs against exhaustive enumeration
and check complete graphs up to n=500 against the closed-form count.
