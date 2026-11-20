# T7: grouped bar chart of z scores for the two departments
import matplotlib

matplotlib.use("Agg")           # save to a file, don't open a window

import matplotlib.pyplot as plt


def plot_zscores(z_a, z_b, dept_a, dept_b, R, filename="zscores.png"):
    classes = list(range(1, 14))
    w = 0.4
    left = [c - w / 2 for c in classes]
    right = [c + w / 2 for c in classes]

    plt.figure(figsize=(11, 5))
    plt.bar(left, z_a, w, label="Dept " + str(dept_a))
    plt.bar(right, z_b, w, label="Dept " + str(dept_b))

    # dashed lines at +2 and -2
    plt.axhline(2, color="black", linestyle="--", linewidth=1)
    plt.axhline(-2, color="black", linestyle="--", linewidth=1)
    plt.axhline(0, color="gray", linewidth=0.5)

    plt.xticks(classes)
    plt.xlabel("Triad class")
    plt.ylabel("Z-score")
    plt.title(f"R = {R}: Triad Z-scores, Dept {dept_a} vs Dept {dept_b}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    print("saved", filename)


# small test with made up numbers
if __name__ == "__main__":
    a = [3, -1, 5, 0, 2.5, -3, 1, 4, 0, 2, -2.5, 1, 6]
    b = [1, 2, -4, 0, 3, 1, -1, 2, 5, 0, 1, -3, 2]
    plot_zscores(a, b, 4, 36, 1360, "test_plot.png")