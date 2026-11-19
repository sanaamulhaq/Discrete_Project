def read_pairs(path):
    pairs = []
    with open(path) as f:
        for line in f:
            if not line.strip():
                continue
            u, v = line.split()
            pairs.append((int(u), int(v)))
    return pairs


def clean_edges(pairs):
    edges = set()
    for u, v in pairs:
        if u == v:
            continue
        edges.add((u, v))
    return edges


def build_membership(label_pairs):
    dept_of = dict(label_pairs)

    members = {}
    for node, dept in label_pairs:
        if dept not in members:
            members[dept] = set()
        members[dept].add(node)

    return dept_of, members


def count_internal(edges, dept_of, members):
    internal = {dept: 0 for dept in members}
    for u, v in edges:
        if dept_of[u] == dept_of[v]:
            internal[dept_of[u]] += 1
    return internal


def top_20(internal):
    sorted_depts = sorted(internal, key=lambda d: (-internal[d], d))
    top20 = sorted_depts[:20]
    for d in top20:
        print(d, internal[d])
    return top20


def find_pair(R, top20):
    pairs = []
    for i in range(20):
        for j in range(i + 1, 20):
            pairs.append((i, j))

    i, j = pairs[R % 190]
    dept_A = top20[i]
    dept_B = top20[j]
    return dept_A, dept_B


def induced_subgraph(edges, member_set):
    sub = set()
    for u, v in edges:
        if u in member_set and v in member_set:
            sub.add((u, v))
    return sub
