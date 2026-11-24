# Discrete_Project

Discrete Structures project - Finding network motifs in an email network

## Group members

- Muhammad Sanaam Ul Haq - 24I-0658 - Section A
- Uqba - 25I-0702 - Section A

## Our parameters

R = 0658 + 0702 = 1360

- Pair number = 1360 mod 190 = 30, which is pair (1, 13)
- Department A = top20[1] = Dept 4 (109 nodes, 1167 edges)
- Department B = top20[13] = Dept 36 (22 nodes, 208 edges)
- Number of random networks = 20 + (1360 mod 31) = 47
- Swap attempts = (5 + (1360 mod 6)) x edges = 9 x edges
- Seed = 1360. We used seed R + i for random graph number i (i = 0 to 46) so every graph is different but the results are the same every time we run it.

Top 20 departments (dept: internal edges):
14: 1506, 4: 1167, 7: 679, 21: 601, 1: 502, 10: 472, 17: 441, 0: 426, 15: 357, 11: 339, 19: 306, 13: 279, 16: 236, 36: 208, 5: 147, 9: 146, 8: 134, 22: 118, 37: 99, 20: 70

## How to run

Need python and matplotlib (matplotlib is only used for the chart).

```
pip install matplotlib
python main.py
```

The data files are in the data folder. main.py prints the parameters, the top 20 list, the triad counts and the z-score tables for both departments, and saves the chart as zscores.png.

We removed self loops and duplicate edges first, so 25571 edges became 24929.

## Files

- importdata.py - reads the data, removes self loops and duplicates, finds top 20 and our departments, makes the subgraphs

- params.py - R and the other parameters

- triads.py - triad_class (using the canonical code) and triad_census. The hand example is written in the comments

- randomize.py - randomize(edges, attempts, seed) using double edge swaps. It has an assert to check in and out degrees don't change

- zscores.py - mean, std (population) and z-score for each class

- plot.py - the bar chart

- main.py - runs everything

- check_census.py - only for checking our T4 counts against nx.triadic_census (needs pip install networkx)

We did not use networkx or any graph library in our solution. Everything is written by us using lists, sets and dicts.

The only exception is check_census.py, which we used to check our T4 counts against nx.triadic_census, as the project statement allows. It is not used by main.py. networkx uses a different class order, so the script maps its triad names to our class numbers. Both departments match.

## Results

Triad counts:

```
Class   Dept 4   Dept 36
1       820      42
2       597      10
3       3186     199
4       407      0
5       104      8
6       255      34
7       1774     39
8       3498     140
9       10       0
10      125      14
11      130      4
12      931      133
13      967      187
```

Z-scores:

```
Class   Dept 4    Dept 36
1       -18.42    -3.06
2       -20.10    -4.26
3       0.16      1.27
4       -19.86    -2.87
5       -10.74    -2.08
6       -9.70     -3.23
7       -6.88     -0.61
8       29.30     6.07
9       -9.13     -2.38
10      -19.41    -3.90
11      -12.74    -2.69
12      0.26      -4.26
13      27.84     4.33
```

So class 8 and class 13 are motifs in both departments. Most of the other classes are anti motifs.

![chart](zscores.png)

## How the two departments are different

In both departments the motifs are class 8 and class 13. Class 8 is when one person emails back and forth with two people but those two don't email each other, and class 13 is when all three people email each other both ways. Almost all the one way patterns are anti motifs, so people in both departments usually reply to each other instead of just sending one way. Dept 4 is big (109 people) and its z-scores for these are very high (29.3 and 27.8). We think this means there are some central people who talk with a lot of others who don't talk to each other, plus some small groups where everyone talks. Dept 36 is small (22 people) but has a lot of edges for its size, so the random graphs already have many triangles and the z-scores are smaller (6.07 and 4.33). Also class 12 is an anti-motif in Dept 36 but not in Dept 4, which means in Dept 36 if three people are talking it is usually all of them both ways. So Dept 36 is more like one small team where everyone talks to everyone.

## Contributions

Sanaam:
- T1 - loading and cleaning data, top 20, parameters (importdata.py, params.py)
- T2 - subgraphs for both departments
- T3 - triad_class and the hand example (triads.py)
- T4 - counting the triads (triads.py)
- first part of main.py

Uqba:
- T5 - randomize function and degree check (randomize.py)
- T6 - z-scores (zscores.py)
- T7 - bar chart (plot.py)
- second part of main.py (random graphs, z-scores, chart)

Both: T8, README and the video.