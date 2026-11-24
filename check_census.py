# Checks our T4 counts against nx.triadic_census.
# The project allows nx.triadic_census ONLY for checking T4. main.py does not use it.
# Needs: pip install networkx
import networkx as nx

import importdata
import params
import triads

# networkx triad name -> our class number (networkx uses a different order)
NX_TO_CLASS = {"021D": 1, "021C": 2, "111U": 3, "021U": 4, "030T": 5,
               "120U": 6, "111D": 7, "201": 8, "030C": 9, "120C": 10,
               "120D": 11, "210": 12, "300": 13}


def check(dept, members, edges):
    sub = importdata.induced_subgraph(edges, members[dept])
    ours = triads.triad_census(sub)

    G = nx.DiGraph()
    G.add_nodes_from(members[dept])
    G.add_edges_from(sub)
    census = nx.triadic_census(G)

    theirs = [0] * 13
    for name, k in NX_TO_CLASS.items():
        theirs[k - 1] = census[name]

    print("Dept", dept, "->", "MATCH" if ours == theirs else "MISMATCH")
    print("  ours:    ", ours)
    print("  networkx:", theirs)


if __name__ == "__main__":
    edges = importdata.clean_edges(importdata.read_pairs("data/email-Eu-core.txt"))
    labels = importdata.read_pairs("data/email-Eu-core-department-labels.txt")
    dept_of, members = importdata.build_membership(labels)
    internal = importdata.count_internal(edges, dept_of, members)
    top20 = importdata.top_20(internal)
    A, B = importdata.find_pair(params.R, top20)
    check(A, members, edges)
    check(B, members, edges)
