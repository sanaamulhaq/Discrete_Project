# CS1005 Discrete Structures - Network Motifs project
# R = 658 + 702 = 1360
# Pair number = 1360 mod 190 = 30 -> (1, 13) -> Dept 4 and Dept 36
# Random networks = 20 + (1360 mod 31) = 47
# Swap attempts = (5 + (1360 mod 6)) x edges = 9 x edges
# Seed = 1360 (R + i for random graph i)
import importdata
import params
import triads

params.print_params()


raw = importdata.read_pairs("data/email-Eu-core.txt")
edges = importdata.clean_edges(raw)
print("Raw edges: ", len(raw))
print("clean eges: ", len(edges))

labels = importdata.read_pairs("data/email-Eu-core-department-labels.txt")
dept_of, members = importdata.build_membership(labels)
print("people: ", len(dept_of), "departments: ", len(members))

internal = importdata.count_internal(edges, dept_of, members)
top20 = importdata.top_20(internal)


R = params.R # 658 + 702
A, B = importdata.find_pair(R, top20)
print("Dept A: ", A, "Dept B: ", B)

sub_a = importdata.induced_subgraph(edges, members[A])
sub_b = importdata.induced_subgraph(edges, members[B])
counts_a = triads.triad_census(sub_a)
counts_b = triads.triad_census(sub_b)

print("Class Department: ", A, "Dept", B)

for k in range(13):
    print(k+1, "    ", counts_a[k], "     ", counts_b[k])

print("A: ", len(members[A]), "nodes, ", len(sub_a), "edges")
print("B: ", len(members[B]), "nodes, ", len(sub_b), "edges")


# T5 - T7: random graphs, z-scores and chart
from randomize import randomize
from zscores import zscores, print_table
from plot import plot_zscores

n_random = params.NUM_RANDOM     # 47 random graphs
mult = params.SWAP_MULTIPLIER    # attempts = 9 x edges


def random_counts(sub):
    attempts = mult * len(sub)
    result = []
    for i in range(n_random):
        g = randomize(sub, attempts, R + i)     # seed R + i for graph i
        result.append(triads.triad_census(g))
    return result


rand_a = random_counts(sub_a)
rand_b = random_counts(sub_b)

z_a, mean_a, std_a = zscores(counts_a, rand_a)
z_b, mean_b, std_b = zscores(counts_b, rand_b)
print_table("Dept " + str(A), counts_a, z_a, mean_a, std_a)
print_table("Dept " + str(B), counts_b, z_b, mean_b, std_b)

plot_zscores(z_a, z_b, A, B, R, "zscores.png")