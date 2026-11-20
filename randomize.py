# T5: randomize the graph using double-edge swaps
import random


def get_degrees(edges):
    # count out degree and in degree of every node
    out_deg = {}

    in_deg = {}

    for u, v in edges:
        out_deg[u] = out_deg.get(u, 0) + 1

        in_deg[v] = in_deg.get(v, 0) + 1
        
    return out_deg, in_deg


def randomize(edges, attempts, seed):
    
    gen = random.Random(seed)       # same seed -> same random graph

    edge_list = list(edges)         # to pick random edges by index
    edge_set = set(edges)           # to check if an edge exists
   
    n = len(edge_list)
   
    if n < 2:
        return edge_set

    for _ in range(attempts):
        i = gen.randrange(n)
        j = gen.randrange(n)
        a, b = edge_list[i]
        c, d = edge_list[j]

        # reject: self loop
        if a == d or c == b:
            continue

        # reject: edge already exists
        if (a, d) in edge_set or (c, b) in edge_set:
            continue

        # swap a->b, c->d  into  a->d, c->b
        edge_set.remove((a, b))
        edge_set.remove((c, d))
        edge_set.add((a, d))
        edge_set.add((c, b))
        edge_list[i] = (a, d)
        edge_list[j] = (c, b)

    # in and out degrees must be the same as before
    old_out, old_in = get_degrees(edges)
    new_out, new_in = get_degrees(edge_set)
    assert old_out == new_out, "out degree changed"
    assert old_in == new_in, "in degree changed"

    return edge_set


# small test
if __name__ == "__main__":
    g = {(1, 2), (2, 3), (3, 1), (1, 4), (4, 2), (5, 1), (3, 5), (2, 5)}
    r = randomize(g, 9 * len(g), 1360)
    print("before:", sorted(g))
    print("after: ", sorted(r))
    print("degrees ok")