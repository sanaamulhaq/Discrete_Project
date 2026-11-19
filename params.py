# Last 4 digits of each member's roll number
# 24I-0658 (Sanaam), 25I-0702 (Uqba)
ROLL_LAST4 = [658, 702]

R = sum(ROLL_LAST4)                  # R = 1360

PAIR_NUMBER = R % 190                # index into the 190 (i, j) pairs of top-20
NUM_RANDOM = 20 + (R % 31)           # number of random networks
SWAP_MULTIPLIER = 5 + (R % 6)        # swap attempts = multiplier * edges
SEED = R                             # random seed


def swap_attempts(num_edges):
    # Swap attempts for one random network of a department
    return SWAP_MULTIPLIER * num_edges


def print_params():
    print("R =", R)
    print("Pair number =", PAIR_NUMBER)
    print("Random networks =", NUM_RANDOM)
    print("Swap attempts = %d x edges" % SWAP_MULTIPLIER)
    print("Seed =", SEED)
