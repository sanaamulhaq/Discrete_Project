# T3 + T4: triad classification and triad census
from itertools import combinations, permutations

# Bit k is 1 when edge EDGE_BITS[k] is present (fixed order from the PDF)
EDGE_BITS = [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]

# 13 connected canonical codes -> class 1..13
CODE_TO_CLASS = {3: 1, 6: 2, 7: 3, 10: 4, 11: 5, 15: 6, 21: 7,
                 23: 8, 25: 9, 27: 10, 30: 11, 31: 12, 63: 13}

# Hand example (T3): nodes {1, 2, 3}, edges 1->2, 2->1, 1->3
#
#   ordering (x0,x1,x2)   edges present (as bits)           code
#   (1, 2, 3)             0->1, 0->2, 1->0   = 1+2+4          7
#   (1, 3, 2)             0->1, 0->2, 2->0   = 1+2+16        19
#   (2, 1, 3)             0->1, 1->0, 1->2   = 1+4+8         13
#   (2, 3, 1)             0->2, 2->0, 2->1   = 2+16+32       50
#   (3, 1, 2)             1->0, 1->2, 2->1   = 4+8+32        44
#   (3, 2, 1)             1->2, 2->0, 2->1   = 8+16+32       56
#
#   canonical code = min = 7  ->  Class 3


def triad_class(a, b, c, edges):
    # Returns class 1..13, or 0 if the triad is not connected
    best = 64                                   # larger than any 6-bit code
    for order in permutations((a, b, c)):       # all 6 orderings
        code = 0
        for k, (i, j) in enumerate(EDGE_BITS):
            if (order[i], order[j]) in edges:   # edge x_i -> x_j present
                code |= 1 << k                  # set bit k
        best = min(best, code)                  # canonical = smallest code
    return CODE_TO_CLASS.get(best, 0)


def neighbours(edges):
    # Undirected neighbour sets: v is a neighbour of u if u->v or v->u
    nbrs = {}
    for u, v in edges:
        nbrs.setdefault(u, set()).add(v)
        nbrs.setdefault(v, set()).add(u)
    return nbrs


def triad_census(edges):
    # counts[k-1] = number of connected triads of class k
    # Every connected triad has a node adjacent to the other two,
    # so we only check pairs of neighbours of each node.
    nbrs = neighbours(edges)
    counts = [0] * 13
    seen = set()
    for x in nbrs:
        for y, z in combinations(sorted(nbrs[x]), 2):
            key = tuple(sorted((x, y, z)))      # same triad, any centre
            if key in seen:                     # already counted
                continue
            seen.add(key)
            counts[triad_class(x, y, z, edges) - 1] += 1
    return counts
