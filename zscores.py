# T6: z scores of the 13 triad classes
def mean_std(values):
    
    # mean and population std 
    n = len(values)
    mean = sum(values) / n
    var = sum((x - mean) ** 2 for x in values) / n
    return mean, var ** 0.5


def zscores(real, random_counts):
    # real = 13 counts of the real graph
    # random_counts = one list of 13 counts for each random graph
    z = []
    means = []
    stds = []
    for k in range(13):
        vals = [c[k] for c in random_counts]
        mu, sd = mean_std(vals)
       
        if sd == 0:
            z.append(0.0)
        else:
            z.append((real[k] - mu) / sd)
        means.append(mu)
        stds.append(sd)
    return z, means, stds


def result(zk):
    if zk > 2:
        return "motif"
   
    if zk < -2:
        return "anti-motif"
    return "-"


def print_table(name, real, z, means, stds):
   
    print("\nZ-scores for", name)
   
    print("Class   Real     Mean      Std       Z     Result")
    
    for k in range(13):
        print(f"{k+1:<5} {real[k]:>6} {means[k]:>9.2f} {stds[k]:>8.2f} {z[k]:>8.2f}   {result(z[k])}")


# small test
if __name__ == "__main__":
    real = [10] * 13
    fake = [[8] * 13, [10] * 13, [12] * 13]
    z, m, s = zscores(real, fake)
    print_table("test", real, z, m, s)