"""Differential tests against exhaustive edge-set enumeration."""
import itertools
import math
import random
import subprocess
import sys
import time


def solve(matrix):
    data = str(len(matrix)) + "\n"
    data += "\n".join(" ".join(map(str, row)) for row in matrix) + "\n"
    return int(subprocess.check_output([EXECUTABLE], input=data.encode()))


def brute(matrix):
    n = len(matrix)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)
             if matrix[i][j]]
    answer = 0
    for chosen in itertools.combinations(edges, n - 1):
        if any(a < c < b < d or c < a < d < b
               for (a, b), (c, d) in itertools.combinations(chosen, 2)):
            continue
        parent = list(range(n))

        def root(v):
            while parent[v] != v:
                v = parent[v]
            return v

        for a, b in chosen:
            a, b = root(a), root(b)
            if a == b:
                break
            parent[a] = b
        else:
            answer += 1
    return answer


EXECUTABLE = sys.argv[1] if len(sys.argv) > 1 else "./code"
rng = random.Random(1426)
count = 0
for n in range(1, 8):
    for trial in range(35):
        matrix = [[0] * n for _ in range(n)]
        probability = trial / 34
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j] = matrix[j][i] = int(rng.random() < probability)
        expected = brute(matrix)
        actual = solve(matrix)
        assert actual == expected, (matrix, actual, expected)
        count += 1

# Complete graphs have the known noncrossing-tree count C(3n-3,n-1)/(2n-1).
for n in [8, 15, 50, 100, 500]:
    matrix = [[int(i != j) for j in range(n)] for i in range(n)]
    expected = math.comb(3 * n - 3, n - 1) // (2 * n - 1) % 1000000007
    start = time.monotonic()
    assert solve(matrix) == expected
    print(f"Complete graph n={n}: passed in {time.monotonic() - start:.3f}s")
print(f"Passed {count} exhaustive differential cases.")
