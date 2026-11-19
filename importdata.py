def read_pairs(path):
    pairs = []
    with open(path) as f:
        for line in f:
            if not line.strip():
                continue
            u, v = line.split()
            pairs.append((int(u), int(v)))
    return pairs
