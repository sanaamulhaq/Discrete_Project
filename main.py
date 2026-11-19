# testing importdata.py
#
import importdata
import params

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

print("A: ", len(members[A]), "nodes, ", len(sub_a), "edges")
print("B: ", len(members[B]), "nodes, ", len(sub_b), "edges")
